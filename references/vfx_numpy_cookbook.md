# VFX NumPy / OpenCV / FFmpeg Cookbook (Production-Verified)

Copy-paste-ready functions extracted directly from `story_promo_ultra.mp4` and `music_reel_dangerous.mp4`. Every edge-case bug encountered in production is already patched below.

## 1. Audio Mastering, Beat Detection & 30fps 808 Envelope

### Pick the Best Drop Window First
Scan the full song at 1s and 0.1s resolution using a Butterworth bandpass (`35–130 Hz` for phonk/trap 808s, `40–150 Hz` for disco/pop kicks). Score windows by `post_drop_bass - pre_drop_bass` (`best_drop`) and peak RMS.

```bash
# Master 30s aggressive promo audio (broadcast -13.5 LUFS, zero clipping)
ffmpeg -y -v error -ss 35.000 -t 30.000 -i input.webm \
  -af "afade=t=in:st=0:d=0.18,afade=t=out:st=28.6:d=1.4,loudnorm=I=-13.5:TP=-1.0:LRA=9" \
  -ar 48000 -ac 2 story_audio_master.wav

# Boost punch on classic/disco tracks (e.g., Music Reel 145-179s)
ffmpeg -y -v error -ss 145.000 -t 34.000 -i music_reel_src.webm \
  -af "equalizer=f=75:t=q:w=1.1:g=3.5,equalizer=f=3200:t=q:w=1.5:g=1.5,acompressor=threshold=-16dB:ratio=3:attack=8:release=110:makeup=2,afade=t=in:st=0:d=0.18,afade=t=out:st=32.7:d=1.3,loudnorm=I=-13.5:TP=-1.0:LRA=9" \
  -ar 48000 -ac 2 music_reel_v5_master.wav
```

```python
import wave, json, subprocess, numpy as np, scipy.signal as sig

def export_beat_envelope(master_wav, out_json, fps=30, dur=30.0, band=(35, 130), min_gap=0.26, prom=0.12):
    mono = master_wav.replace(".wav", "_mono.wav")
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", master_wav, "-ac", "1", "-ar", "44100", mono], check=True)
    with wave.open(mono, "rb") as wf:
        sr = wf.getframerate()
        raw = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    sos = sig.butter(4, list(band), "bandpass", fs=sr, output="sos")
    low = sig.sosfiltfilt(sos, raw)
    hop = 256
    env = np.array([np.sqrt(np.mean(low[i:i+hop]**2)) for i in range(0, len(low) - hop, hop)])
    efps = sr / hop
    diff = np.maximum(0, np.diff(env, prepend=env[0]))
    ds = np.convolve(diff, np.ones(4) / 4, mode="same")
    ds_n = ds / (np.max(ds) + 1e-6)
    peaks, _ = sig.find_peaks(ds_n, distance=int(efps * min_gap), prominence=prom)
    beats = [round(float(p / efps), 4) for p in peaks]
    n_frames = int(dur * fps)
    bass_f = [float(np.sqrt(np.mean(low[int(f*sr/fps):min(len(low), int((f+1)*sr/fps))]**2))) for f in range(n_frames)]
    bmax = max(bass_f) + 1e-6
    bass_n = [round(x / bmax, 4) for x in bass_f]
    json.dump({"dur": dur, "beats": beats, "bass_30": bass_n}, open(out_json, "w"))
```

### B-P-T Sound Design Layering Rule
1. **Buildup (`3–5` frames pre-lap):** End risers/sweeps on the EXACT cut frame, never after.
2. **Peak:** Combine sharp transient (click/snare/clang) + **mono** sub-bass drop (`<100 Hz`, zero stereo phase cancel!).
3. **Tail:** Decay reverb/sub cleanly (`1.2–1.4s` fade-out at reel end).

---

## 2. Safe Cropping, Alpha Cutouts & Sequence Caching (Zero Bugs)

```python
import os, cv2, numpy as np
from PIL import Image

W, H = 1080, 1920

def fit_cover(rgb, tw=W, th=H):
    """Aspect-preserving cover crop (ZERO stretch distortion)."""
    ih, iw = rgb.shape[:2]
    s = max(tw / iw, th / ih)
    nw, nh = max(tw, int(iw * s) + 2), max(th, int(ih * s) + 2)
    r = cv2.resize(rgb, (nw, nh), interpolation=cv2.INTER_CUBIC)
    x0, y0 = (nw - tw) // 2, (nh - th) // 2
    return r[y0:y0+th, x0:x0+tw].copy()

def load_rgb(path, trim_br=0.0):
    """Use trim_br=0.15 on Gemini Web images to strip bottom-right sparkle watermark."""
    arr = np.array(Image.open(path).convert("RGB"))
    if trim_br > 0:
        h, w = arr.shape[:2]
        arr = arr[:int(h * (1.0 - trim_br)), :int(w * (1.0 - trim_br))]
    return fit_cover(arr, W, H)

def load_cut(rgba_path):
    """Tightly crop transparent cutout + tighten semi-transparent edge fringe."""
    rgba = np.array(Image.open(rgba_path).convert("RGBA"))
    ys, xs = np.where(rgba[:, :, 3] > 24)
    if len(ys) == 0:
        return rgba
    y0, y1 = max(0, ys.min() - 6), min(rgba.shape[0], ys.max() + 7)
    x0, x1 = max(0, xs.min() - 6), min(rgba.shape[1], xs.max() + 7)
    out = rgba[y0:y1, x0:x1].copy()
    out[:, :, 3] = np.clip((out[:, :, 3].astype(np.float32) - 24) * 1.16, 0, 255).astype(np.uint8)
    return out

# CRITICAL: Always key cache by FULL absolute path (never prefix slice [:40]!)
_seq_cache = {}
def get_seq(seq_list, idx):
    idx = max(0, min(len(seq_list) - 1, int(idx)))
    key = seq_list[idx]
    if key not in _seq_cache:
        if len(_seq_cache) > 90:
            _seq_cache.clear()
        _seq_cache[key] = fit_cover(np.array(Image.open(key).convert("RGB")), W, H)
    return _seq_cache[key]
```

### Logo Off-White Background Keying (Brand Crown Lesson)
Sample corner pixel (`bg = arr[5,5]`), use color-distance keying (`alpha = np.clip((np.linalg.norm(rgb - bg, axis=2) - 34.0) / 52.0, 0, 1)`), threshold `alpha[alpha < 0.08] = 0`, then crop to non-zero bbox with `10px` pad. Verify corner alpha == `0` AND inspect on BOTH obsidian dark `(10,12,18)` and white `(240,244,248)` backgrounds.

### 1:1 Feathered Sky Double-Exposure Eyes (Zero Stretch, Zero Box)
```python
# Source R08 is 1080x1920, irises sit around y=765 -> crop y=[450:1130] (680x1080)
# Paste at exact 1:1 scale so irises land dead-center at y=395 in twilight sky
r08_sky_eyes = np.zeros((H, W, 3), dtype=np.uint8)
eye_crop = R08[450:1130, :]
ey0 = 395 - (765 - 450)  # 80
r08_sky_eyes[ey0:ey0 + eye_crop.shape[0], :eye_crop.shape[1]] = eye_crop
eyes_sky_oval = np.exp(-(((xx - W*0.5)/465.0)**2 + ((yy - 395.0)/195.0)**2) * 1.35)
eyes_sky_oval = np.clip(eyes_sky_oval * np.clip((680.0 - yy)/145.0, 0.0, 1.0), 0.0, 1.0)[:, :, None]
```
*Note:* Keep sky eyes **natural poster blend** (`glow_col=None`); intense crimson eye glow reads best on full-frame macro `R08`, not tiny distant sky eyes.

### 9:16 Safe-Zone Framing Table
- **Core horizontal safe zone:** center `60–70%` width (`x ≈ 160..920` on `1080px`).
- **Eye line (vertical rule of thirds):** `25–35%` from top (`y ≈ 480..672` on `1920px`).
- **Headroom:** `10–15%` above hair (`y ≈ 190..285`).
- **Bottom UI danger zone:** `y > 1440` (`25%`) — avoid placing essential URLs/phone numbers below `1520` on IG Reels/Shorts; CTA blocks around `y = 1220..1460` stay clear of captions & buttons.

---

## 3. Core Dangerous / Haunted VFX Engine Functions

```python
import math

def ease_exp_snap(u):
    u = max(0.0, min(1.0, u))
    return 1.0 - (1.0 - u) ** 4

def velocity_ramp(u):
    u = max(0.0, min(1.0, u))
    return 0.22 * (u / 0.68) if u < 0.68 else 0.22 + 0.78 * (((u - 0.68) / 0.32) ** 2.9)

def shake_xy(t, bass, amp=20.0):
    mag = amp * (bass ** 1.75)
    return (math.sin(t * 142.0) * mag) / W, (math.cos(t * 116.0) * mag * 0.78) / H

# Precompute grids once at module load
yy, xx = np.mgrid[:H, :W].astype(np.float32)
xn, yn = (xx - W*0.5)/(W*0.5), (yy - H*0.5)/(H*0.5)
DIAG_POS = xx * math.cos(math.radians(34)) + yy * math.sin(math.radians(34))
DIAG_POS_N = (DIAG_POS - DIAG_POS.min()) / (DIAG_POS.max() - DIAG_POS.min() + 1e-6)
DIAG_NEG = (W - xx) * math.cos(math.radians(34)) + yy * math.sin(math.radians(34))
DIAG_NEG_N = (DIAG_NEG - DIAG_NEG.min()) / (DIAG_NEG.max() - DIAG_NEG.min() + 1e-6)
DIAG_MID_POS = xn * math.cos(math.radians(34)) + yn * math.sin(math.radians(34))
DIAG_MID_NEG = xn * math.cos(math.radians(-34)) + yn * math.sin(math.radians(-34))
DIAG_30 = (xx - W*0.5) * math.cos(math.radians(28)) + (yy - H*0.5) * math.sin(math.radians(28))
SCANLINES = (1.0 - 0.08 * ((yy.astype(np.int32) % 4) == 0).astype(np.float32))[:, :, None]

def directional_angle_blur(rgb, k=21, angle_deg=34.0):
    k = max(3, int(k) | 1)
    if k <= 3: return rgb
    kern = np.zeros((k, k), np.float32)
    cv2.line(kern, (0, k // 2), (k - 1, k // 2), 1.0, 1)
    M = cv2.getRotationMatrix2D((k / 2.0 - 0.5, k / 2.0 - 0.5), angle_deg, 1.0)
    kern = cv2.warpAffine(kern, M, (k, k))
    if kern.sum() > 0: kern /= kern.sum()
    return cv2.filter2D(rgb, -1, kern)

def radial_zoom_blur(rgb, strength=0.08, taps=4):
    if strength <= 0.008: return rgb
    acc = rgb.astype(np.float32)
    for k in range(1, taps):
        sc = 1.0 + strength * (k / float(taps))
        nw, nh = int(W * sc), int(H * sc)
        r = cv2.resize(rgb, (nw, nh), interpolation=cv2.INTER_LINEAR)
        x0, y0 = (nw - W) // 2, int((nh - H) * 0.44)
        acc += r[y0:y0+H, x0:x0+W].astype(np.float32)
    return np.clip(acc / float(taps), 0, 255).astype(np.uint8)

def diagonal_rgb_glitch(rgb, px=12, slices=0, seed=0):
    if px <= 0 and slices <= 0: return rgb
    o = rgb.copy()
    if px > 0:
        p = int(px)
        o[:, :, 0] = np.roll(np.roll(rgb[:, :, 0], p, axis=1), -p // 2, axis=0)
        o[:, :, 2] = np.roll(np.roll(rgb[:, :, 2], -p, axis=1), p // 2, axis=0)
    if slices > 0:
        rr = np.random.default_rng(seed)
        for _ in range(slices):
            y0 = int(rr.integers(0, H - 90))
            sh = int(rr.integers(18, 95))
            o[y0:y0+sh] = np.roll(o[y0:y0+sh], int(rr.integers(-62, 62)), axis=1)
    return o

def mono_chrome_hit(rgb, gain=1.14, warm=True):
    """Shadow floor=8..10 preserves black suit lapels & velvet curtain folds."""
    g = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY).astype(np.float32)
    g = np.clip((g - 110) * 1.38 + 128, 10, 255) * gain
    mult = (1.07, 0.96, 0.80) if warm else (0.90, 1.00, 1.12)
    return np.dstack([np.clip(g*mult[0],0,255), np.clip(g*mult[1],0,255), np.clip(g*mult[2],0,255)]).astype(np.uint8)

def haunted_invert_flash(rgb, strength=0.85, tint=(252, 226, 146)):
    g = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY).astype(np.float32)
    inv = np.clip((255.0 - g - 95.0) * 1.62 + 128.0, 0, 255)
    fl = np.dstack([np.clip(inv*tint[c]/255.0, 0, 255) for c in range(3)])
    return np.clip(rgb.astype(np.float32)*(1-strength) + fl*strength, 0, 255).astype(np.uint8)

def haunted_eye_flash(fr, iris_y=765, lx=295, rx=785, col=(255, 38, 62), strength=0.75):
    if strength <= 0.02: return fr
    e1 = np.exp(-(((xx-lx)/92.0)**2 + ((yy-iris_y)/48.0)**2))
    e2 = np.exp(-(((xx-rx)/92.0)**2 + ((yy-iris_y)/48.0)**2))
    gl = np.clip(e1 + e2, 0.0, 1.3)[:, :, None] * float(strength)
    core = np.clip((e1 + e2) - 0.35, 0.0, 1.0)[:, :, None] * float(strength)
    return np.clip(fr.astype(np.float32) + gl*np.array(col,np.float32)[None,None,:]*1.22 + core*235.0, 0, 255).astype(np.uint8)

def diagonal_slash_wipe(A, B, u, positive=True, glow_col=(0, 212, 255), edge_w=0.014, angle_blur=True):
    p = ease_exp_snap(u)
    df = DIAG_POS_N if positive else DIAG_NEG_N
    edge = p * 1.16 - 0.08
    mask = np.clip((edge - df) / 0.010, 0.0, 1.0)[:, :, None]
    out = A.astype(np.float32)*(1-mask) + B.astype(np.float32)*mask
    line = np.exp(-(((df - edge) / edge_w) ** 2))[:, :, None]
    core = np.exp(-(((df - edge) / (edge_w * 0.28)) ** 2))[:, :, None]
    out += line * np.array(glow_col, np.float32)[None, None, :] * 1.15 * (1 - 0.35*u) + core * 245.0 * (1 - 0.25*u)
    res = np.clip(out, 0, 255).astype(np.uint8)
    if angle_blur and 0.05 < u < 0.72:
        res = directional_angle_blur(res, int(19 * (1.0 - u)) | 1, 34.0 if positive else -34.0)
    return res

def x_shatter_split(A, B, u, glow_col=(252, 226, 146)):
    p = ease_exp_snap(u)
    shift = int(p * 340)
    quads = [
        ((DIAG_MID_POS >= 0) & (DIAG_MID_NEG >= 0), shift, 0),
        ((DIAG_MID_POS < 0) & (DIAG_MID_NEG < 0), -shift, 0),
        ((DIAG_MID_POS >= 0) & (DIAG_MID_NEG < 0), 0, shift),
        ((DIAG_MID_POS < 0) & (DIAG_MID_NEG >= 0), 0, -shift),
    ]
    out = B.astype(np.float32).copy()
    alpha = max(0.0, 1.0 - p * 1.12)
    if alpha > 0.02:
        Af = A.astype(np.float32)
        for m, dx, dy in quads:
            M = np.float32([[1, 0, dx], [0, 1, dy]])
            ms = cv2.warpAffine(m.astype(np.uint8), M, (W, H), flags=cv2.INTER_NEAREST)[:, :, None].astype(np.float32) * alpha
            out = out * (1 - ms) + cv2.warpAffine(Af, M, (W, H), flags=cv2.INTER_LINEAR) * ms
    fl = max(0.0, 1.0 - u * 1.35)
    bx = np.clip(np.exp(-((DIAG_MID_POS/0.012)**2)) + np.exp(-((DIAG_MID_NEG/0.012)**2)), 0, 1.5)[:, :, None] * fl
    out += bx * np.array(glow_col, np.float32)[None, None, :] * 1.25 + np.clip(bx - 0.35, 0, 1) * 235.0
    res = np.clip(out, 0, 255).astype(np.uint8)
    return radial_zoom_blur(res, 0.14 * (1 - u/0.45), taps=4) if u < 0.45 else res

def pixel_melt_datamosh(A, B, u, seed=7):
    p = u * u * (3 - 2 * u)
    rr = np.random.default_rng(seed)
    out = A.copy()
    for y in range(0, H, 32):
        ye = min(H, y + 32)
        prog = np.clip(p * 1.5 - float(rr.uniform(0, 0.45)), 0.0, 1.0)
        shear = int(rr.integers(-110, 110) * math.sin(prog * math.pi))
        out[y:ye] = np.roll(B[y:ye] if prog > 0.52 else A[y:ye], shear, axis=1)
    return diagonal_rgb_glitch(cv2.addWeighted(out, 0.80, B, 0.20*p, 0), int(14*math.sin(u*math.pi)), slices=3, seed=seed+int(u*10))

def place_slab_3d(canvas, img_rgb, cx, cy, target_w=640, tilt_x=0.0, scale=1.0, opacity=1.0, border_col=(212, 175, 55)):
    """CRITICAL: always guard scale < 0.02 & nw/nh >= 4 so u=0.0 never crashes cv2.resize!"""
    if scale < 0.02 or opacity <= 0.01:
        return canvas
    uh, uw = img_rgb.shape[:2]
    nw = max(4, int(target_w * scale))
    nh = max(4, int(nw * (uh / float(uw))))
    rz = cv2.resize(img_rgb, (nw, nh), interpolation=cv2.INTER_AREA)
    cv2.rectangle(rz, (0, 0), (nw-1, nh-1), border_col, 4)
    sk, ins = int(nh * tilt_x * 0.14), int(nw * abs(tilt_x) * 0.08)
    src = np.float32([[0, 0], [nw, 0], [nw, nh], [0, nh]])
    dst = np.float32(
        [[cx-nw/2+ins, cy-nh/2+sk], [cx+nw/2, cy-nh/2-sk], [cx+nw/2, cy+nh/2+sk], [cx-nw/2+ins, cy+nh/2-sk]]
        if tilt_x >= 0 else
        [[cx-nw/2, cy-nh/2-sk], [cx+nw/2-ins, cy-nh/2+sk], [cx+nw/2-ins, cy+nh/2-sk], [cx-nw/2, cy+nh/2+sk]]
    )
    M = cv2.getPerspectiveTransform(src, dst)
    warped = cv2.warpPerspective(rz, M, (W, H), flags=cv2.INTER_LINEAR)
    mask = cv2.warpPerspective(np.full((nh, nw), 255, np.uint8), M, (W, H), flags=cv2.INTER_LINEAR)
    sh = np.roll(np.roll(cv2.GaussianBlur(mask, (45, 45), 18.0).astype(np.float32)/255.0 * 0.65 * opacity, 22, 0), 18, 1)[:, :, None]
    m = (mask.astype(np.float32)/255.0 * opacity)[:, :, None]
    return np.clip(canvas.astype(np.float32)*(1-sh)*(1-m) + warped.astype(np.float32)*m, 0, 255).astype(np.uint8)

def diagonal_crack_laser(fr, u, positive=True, col=(252, 226, 146)):
    df = DIAG_MID_POS if positive else DIAG_MID_NEG
    along = DIAG_MID_NEG if positive else DIAG_MID_POS
    alive = np.clip(((-1.6 + u * 3.4) - along) / 0.14, 0.0, 1.0)
    w = 0.008 + 0.018 * (u ** 2)
    beam = np.exp(-((df / w) ** 2)) * alive
    halo = np.exp(-((df / (w * 5.0)) ** 2)) * alive * 0.55
    return np.clip(fr.astype(np.float32) + halo[:, :, None]*np.array(col, np.float32)[None,None,:] + beam[:, :, None]*255.0, 0, 255).astype(np.uint8)

def diagonal_ribbon_matrix(imgs, t, bass, positive=True, lanes=3):
    bg = np.full((H, W, 3), 8, np.uint8)
    dcoord = DIAG_30 if positive else -((xx-W*0.5)*math.cos(math.radians(28)) - (yy-H*0.5)*math.sin(math.radians(28)))
    edges = np.linspace(-1120.0, 1120.0, lanes + 1)
    for li in range(lanes):
        mask = ((dcoord >= edges[li]) & (dcoord < edges[li+1])).astype(np.float32)[:, :, None]
        ds = 1.0 if li % 2 == 0 else -1.0
        img = imgs[li % len(imgs)]
        sc = 1.12 + bass * 0.08
        nw, nh = int(W * sc), int(H * sc)
        rz = cv2.resize(img, (nw, nh), interpolation=cv2.INTER_LINEAR)
        x0 = int(np.clip((nw-W)*(0.5 + math.sin(t*2.2 + li*1.4)*0.045*ds), 0, nw-W))
        y0 = int(np.clip((nh-H)*(0.5 + (((t*0.08*ds) % 0.09) - 0.045)), 0, nh-H))
        bg = (bg.astype(np.float32)*(1-mask) + rz[y0:y0+H, x0:x0+W].astype(np.float32)*mask).astype(np.uint8)
    col = (0, 212, 255) if positive else (252, 226, 146)
    for e in edges[1:-1]:
        seam = np.exp(-(((dcoord - e) / 7.5) ** 2))[:, :, None]
        bg = np.clip(bg.astype(np.float32) + seam*np.array(col, np.float32)[None,None,:]*(0.95+0.65*bass), 0, 255).astype(np.uint8)
    return bg

def kaleidoscope_4way(rgb, zoom=1.08):
    nw, nh = int(W * zoom), int(H * zoom)
    r = cv2.resize(rgb, (nw, nh), interpolation=cv2.INTER_LINEAR)
    x0, y0 = (nw - W) // 2, (nh - H) // 2
    q = cv2.resize(r[y0:y0+H, x0:x0+W], (W // 2, H // 2), interpolation=cv2.INTER_LINEAR)
    top = np.hstack([q, cv2.flip(q, 1)])
    return np.vstack([top, cv2.flip(top, 0)])

def add_anamorphic_flare(fr, pos_x=0.5, pos_y=0.38, strength=0.30, col=(255, 212, 138)):
    yy_n = np.linspace(0, 1, H, dtype=np.float32)[:, None]
    xx_n = np.linspace(0, 1, W, dtype=np.float32)[None, :]
    streak = np.exp(-((yy_n-pos_y)**2)/0.0022) * np.exp(-((xx_n-pos_x)**2)/0.38)
    core = np.exp(-(((xx_n-pos_x)**2)/0.055 + ((yy_n-pos_y)**2)/0.025))
    return np.clip(fr.astype(np.float32) + ((streak*0.55 + core*0.85)*strength)[:, :, None]*np.array(col, np.float32)[None,None,:], 0, 255).astype(np.uint8)

def anchor_cut(canvas, rgba, cx, bottom_y=H, scale=1.0, opacity=1.0, rim_col=(252, 226, 146), rim_strength=0.45, tint=None):
    if opacity <= 0.01 or scale < 0.02: return canvas
    sh, sw = rgba.shape[:2]
    nw, nh = max(2, int(sw*scale)), max(2, int(sh*scale))
    img = cv2.resize(rgba, (nw, nh), interpolation=cv2.INTER_LINEAR)
    x0, y0 = int(cx - nw/2), int(bottom_y - nh)
    cx0, cy0, cx1, cy1 = max(0, x0), max(0, y0), min(W, x0+nw), min(H, y0+nh)
    if cx0 >= cx1 or cy0 >= cy1: return canvas
    sub = img[cy0-y0:cy1-y0, cx0-x0:cx1-x0]
    a = (sub[:, :, 3:4].astype(np.float32)/255.0) * float(opacity)
    rgb = np.clip(sub[:, :, :3].astype(np.float32) * tint[None,None,:], 0, 255) if tint is not None else sub[:, :, :3].astype(np.float32)
    sa = cv2.GaussianBlur(sub[:, :, 3], (25, 25), 9.0).astype(np.float32)/255.0 * 0.56 * opacity
    sy0, sx0, sy1, sx1 = max(0, cy0+16), max(0, cx0+14), min(H, cy1+16), min(W, cx1+14)
    if sx1 > sx0 and sy1 > sy0:
        canvas[sy0:sy1, sx0:sx1] = (canvas[sy0:sy1, sx0:sx1].astype(np.float32)*(1-sa[:sy1-sy0,:sx1-sx0,None])).astype(np.uint8)
    if rim_col is not None and rim_strength > 0:
        edge = np.clip((cv2.dilate(sub[:, :, 3], np.ones((7,7),np.uint8)).astype(np.float32) - sub[:, :, 3].astype(np.float32))/255.0, 0, 1)
        edge = cv2.GaussianBlur(edge, (9, 9), 2.8)[:, :, None] * rim_strength * opacity
        canvas[cy0:cy1, cx0:cx1] = np.clip(canvas[cy0:cy1, cx0:cx1].astype(np.float32) + edge*np.array(rim_col,np.float32)[None,None,:], 0, 255).astype(np.uint8)
    canvas[cy0:cy1, cx0:cx1] = np.clip(canvas[cy0:cy1, cx0:cx1].astype(np.float32)*(1-a) + rgb*a, 0, 255).astype(np.uint8)
    return canvas

def place_logo_glow(canvas, logo_rgba, cx, cy, width_px=380, opacity=1.0, glow_col=(0, 212, 255), glow_strength=0.80):
    if opacity <= 0.01 or width_px < 4: return canvas
    lh, lw = logo_rgba.shape[:2]
    sc = width_px / float(lw)
    nw, nh = max(2, int(lw*sc)), max(2, int(lh*sc))
    lg = cv2.resize(logo_rgba, (nw, nh), interpolation=cv2.INTER_AREA)
    x0, y0 = int(cx - nw/2), int(cy - nh/2)
    cx0, cy0, cx1, cy1 = max(0, x0), max(0, y0), min(W, x0+nw), min(H, y0+nh)
    if cx0 >= cx1 or cy0 >= cy1: return canvas
    sub = lg[cy0-y0:cy1-y0, cx0-x0:cx1-x0]
    a = (sub[:, :, 3:4].astype(np.float32)/255.0) * float(opacity)
    ga = cv2.GaussianBlur(sub[:, :, 3], (41, 41), 15.0).astype(np.float32)/255.0
    lrgb = np.clip(sub[:, :, :3].astype(np.float32)*1.24 + 18, 0, 255)
    dst = canvas[cy0:cy1, cx0:cx1].astype(np.float32) + ga[:,:,None]*np.array(glow_col,np.float32)[None,None,:]*glow_strength*opacity
    canvas[cy0:cy1, cx0:cx1] = np.clip(dst*(1-a) + lrgb*a, 0, 255).astype(np.uint8)
    return canvas

def grade_imperial(fr, contrast=1.18, crush=9.0, cool_shadow=False):
    x = (fr.astype(np.float32) - crush) * contrast
    if cool_shadow:
        sh = np.clip(1.0 - (np.mean(x, axis=2, keepdims=True)/255.0)*1.6, 0.0, 1.0)
        x[:, :, 0] -= sh[:, :, 0]*10
        x[:, :, 2] += sh[:, :, 0]*22
    return np.clip(x, 0, 255).astype(np.uint8)

def render_text_layer(lines, cy, glow_col=(212, 175, 55), bg_scrim=0.0):
    from PIL import ImageDraw, ImageFilter
    img = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    total_h = sum(fnt.getbbox(txt)[3] - fnt.getbbox(txt)[1] + gap for txt, fnt, _, gap in lines)
    y = int(cy - total_h / 2)
    if bg_scrim > 0:
        sc = Image.new("RGBA", (W, H), (0, 0, 0, 0))
        ImageDraw.Draw(sc).rounded_rectangle([64, max(0, y-34), W-64, min(H, y+total_h+34)], radius=24, fill=(4, 6, 12, int(255*bg_scrim)))
        img = Image.alpha_composite(img, sc)
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    gd, cur_y = ImageDraw.Draw(glow), y
    for txt, fnt, _, gap in lines:
        bb = fnt.getbbox(txt)
        gd.text(((W-(bb[2]-bb[0]))//2 - bb[0], cur_y - bb[1]), txt, font=fnt, fill=(*glow_col, 210))
        cur_y += (bb[3]-bb[1]) + gap
    img = Image.alpha_composite(img, glow.filter(ImageFilter.GaussianBlur(radius=14)))
    dr, cur_y = ImageDraw.Draw(img), y
    for txt, fnt, col, gap in lines:
        bb = fnt.getbbox(txt)
        tx, ty = (W-(bb[2]-bb[0]))//2 - bb[0], cur_y - bb[1]
        dr.text((tx+4, ty+5), txt, font=fnt, fill=(0, 0, 0, 230))
        dr.text((tx, ty), txt, font=fnt, fill=(*col, 255))
        cur_y += (bb[3]-bb[1]) + gap
    return np.array(img)

# ------------------------------------------------------------------
# 5. Anti-Template Non-Diagonal Transitions, 8 Color Worlds & 2.5D Depth
# ------------------------------------------------------------------
COLOR_WORLDS = {
    "noir_blood":     {"sh": (8, 8, 10),    "hi": (236, 230, 220), "accent": (217, 30, 42),  "cool": (0.94, 0.92, 0.96), "contrast": 1.24, "crush": 14.0},
    "cyber_acid":     {"sh": (5, 7, 11),    "hi": (255, 255, 255), "accent": (183, 255, 0),  "cool": (0.95, 1.04, 0.96), "contrast": 1.20, "crush": 10.0},
    "arctic_steel":   {"sh": (10, 17, 26),  "hi": (240, 246, 252), "accent": (138, 216, 255),"cool": (0.88, 0.98, 1.12), "contrast": 1.14, "crush": 8.0},
    "tokyo_neon":     {"sh": (11, 6, 20),   "hi": (0, 240, 255),   "accent": (255, 46, 147), "cool": (1.02, 0.90, 1.12), "contrast": 1.22, "crush": 12.0},
    "desert_amber":   {"sh": (18, 11, 6),   "hi": (245, 214, 168), "accent": (255, 140, 36), "cool": (1.10, 0.98, 0.84), "contrast": 1.16, "crush": 10.0},
    "emerald_velvet": {"sh": (6, 17, 12),   "hi": (216, 255, 233), "accent": (22, 224, 123), "cool": (0.88, 1.08, 0.96), "contrast": 1.18, "crush": 10.0},
    "silver_gelatin": {"sh": (4, 4, 4),     "hi": (255, 255, 255), "accent": (168, 168, 168),"cool": (1.00, 1.00, 1.00), "contrast": 1.28, "crush": 14.0},
    "obsidian_gold":  {"sh": (5, 5, 5),     "hi": (252, 226, 146), "accent": (212, 175, 55), "cool": (0.94, 0.98, 1.06), "contrast": 1.18, "crush": 10.0},
}

def color_world_grade(fr, world="arctic_steel"):
    cfg = COLOR_WORLDS.get(world, COLOR_WORLDS["arctic_steel"])
    x = (fr.astype(np.float32) - cfg["crush"]) * cfg["contrast"]
    if world == "silver_gelatin":
        g = cv2.cvtColor(np.clip(x, 0, 255).astype(np.uint8), cv2.COLOR_RGB2GRAY).astype(np.float32)
        return np.dstack([g, g, g]).astype(np.uint8)
    tint = np.array(cfg["cool"], np.float32)[None, None, :]
    lum = np.clip(np.mean(x, axis=2, keepdims=True) / 255.0, 0.0, 1.0)
    sh_w = np.clip(1.0 - lum * 1.4, 0.0, 1.0)
    x = x * (1.0 - 0.35 * sh_w) + (x * tint) * (0.35 * sh_w)
    return np.clip(x, 0, 255).astype(np.uint8)

def iris_portal_wipe(A, B, u, cx=W * 0.5, cy=H * 0.42, feather=85.0, rim_col=(138, 216, 255)):
    """Circular lens/portal zoom-through reveal (zero diagonal blades!)."""
    p = ease_exp_snap(u)
    dist = np.hypot(xx - cx, yy - cy)
    max_r = math.hypot(W, H) * 0.72
    rad = p * max_r
    mask = np.clip((rad - dist) / max(8.0, feather), 0.0, 1.0)[:, :, None]
    out = A.astype(np.float32) * (1.0 - mask) + B.astype(np.float32) * mask
    rim = np.exp(-(((dist - rad) / max(10.0, feather * 0.32)) ** 2))[:, :, None] * (1.0 - 0.6 * u)
    return np.clip(out + rim * np.array(rim_col, np.float32)[None, None, :] * 0.9, 0, 255).astype(np.uint8)

def film_burn_transition(A, B, u, col=(255, 118, 28)):
    """Organic 35mm amber/crimson light-leak flash melting A into B at u=0.50."""
    base = A if u < 0.50 else B
    leak_x = W * (1.25 - u * 1.50)
    leak_y = H * (0.35 + 0.30 * math.sin(u * math.pi))
    glow = np.exp(-(((xx - leak_x) / 420.0) ** 2 + ((yy - leak_y) / 680.0) ** 2))
    env = math.sin(max(0.0, min(1.0, u)) * math.pi) ** 1.3
    fl = (glow * env * 1.25)[:, :, None] * np.array(col, np.float32)[None, None, :]
    b = base.astype(np.float32) / 255.0
    t = np.clip(fl / 255.0, 0.0, 1.0)
    return np.clip((1.0 - (1.0 - b) * (1.0 - t)) * 255.0, 0, 255).astype(np.uint8)

def liquid_warp(fr, amp=18.0, freq=0.022, phase=0.0):
    """Smooth optical heat-haze / liquid ripple displacement."""
    if amp <= 0.3:
        return fr
    map_x = (xx + np.sin(yy * freq + phase) * amp).astype(np.float32)
    map_y = (yy + np.cos(xx * freq * 0.8 + phase * 1.1) * amp * 0.7).astype(np.float32)
    return cv2.remap(fr, map_x, map_y, interpolation=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT_101)

def split_door_wipe(A, B, u, vertical=True, edge_col=(255, 255, 255)):
    """Clean editorial sliding gate opening outward from center."""
    p = ease_exp_snap(u)
    out = B.astype(np.float32).copy()
    if vertical:
        half = W // 2
        off = int(p * (half + 20))
        if half - off > 0:
            out[:, :half - off] = A[:, off:half]
            out[:, half + off:] = A[:, half:W - off]
            for xline in (half - off, half + off):
                if 0 <= xline < W:
                    out[:, max(0, xline - 2):min(W, xline + 2)] = np.array(edge_col, np.float32)
    else:
        half = H // 2
        off = int(p * (half + 20))
        if half - off > 0:
            out[:half - off, :] = A[off:half, :]
            out[half + off:, :] = A[half:H - off, :]
            for yline in (half - off, half + off):
                if 0 <= yline < H:
                    out[max(0, yline - 2):min(H, yline + 2), :] = np.array(edge_col, np.float32)
    return np.clip(out, 0, 255).astype(np.uint8)

def step_print_echo(history_frames, decay=0.58):
    """Wong Kar-wai shutter-echo trail from rolling history buffer (newest last)."""
    acc = history_frames[-1].astype(np.float32) / 255.0
    w = decay
    for prev in reversed(history_frames[:-1]):
        p = (prev.astype(np.float32) / 255.0) * w
        acc = 1.0 - (1.0 - acc) * (1.0 - p)
        w *= decay
    return np.clip(acc * 255.0, 0, 255).astype(np.uint8)

def multi_plane_dolly(bg_rgb, cut_rgba, u, bass=0.0, text_rgba=None, rim_col=(240, 246, 252), rim_strength=0.28):
    """2.5D alive-motion rig: BG pans slower & zooms deeper, giant text sits BETWEEN BG & foreground cutout!"""
    bg_z = 1.04 + u * 0.14 + bass * 0.03
    nw, nh = int(W * bg_z), int(H * bg_z)
    b_r = cv2.resize(cv2.GaussianBlur(bg_rgb, (19, 19), 5.5), (nw, nh), interpolation=cv2.INTER_LINEAR)
    bx0 = int(np.clip((nw - W) * (0.5 - (u - 0.5) * 0.14), 0, nw - W))
    by0 = int(np.clip((nh - H) * 0.5, 0, nh - H))
    canvas = b_r[by0:by0 + H, bx0:bx0 + W].copy()
    if text_rgba is not None:
        tx_shift = int((u - 0.5) * -90)
        t_ov = np.roll(text_rgba, tx_shift, axis=1)
        ta = t_ov[:, :, 3:4].astype(np.float32) / 255.0
        canvas = np.clip(canvas.astype(np.float32) * (1.0 - ta) + t_ov[:, :, :3].astype(np.float32) * ta, 0, 255).astype(np.uint8)
    fg_cx = W * 0.5 + (u - 0.5) * 58
    fg_sc = 1.14 + u * 0.06 + bass * 0.025
    return anchor_cut(canvas, cut_rgba, fg_cx, H, scale=fg_sc, rim_col=rim_col, rim_strength=rim_strength)
```

---

## 4. Dark-Luxury Color Grading & Pre-/Post-QA Harness
- **Obsidian + Teal + Champagne Gold:** Anchor shadows slightly dark (`crush=8–18`), `contrast=1.16–1.28`, push shadow blue `+18–24` / red `-10` (`cool_shadow=True`), add subtle warm anamorphic streak (`(255, 212, 138)`), vignette `0.35 * r^2`, fine half-res grain (`sigma=3.2–4.2`).
- **Pre-Render `--preview` + `--check`:** Always render a `22–24` tile contact sheet (`220×391` each, `6×4` grid) AND assert `render_frame(f).shape == (1920, 1080, 3)` at EVERY act/cut boundary frame (`t_cut - 1/30`, `t_cut`, `t_cut + 1/30`).
- **Exact FFmpeg Pipe + Splice Safety:**
  - Always encode both halves of any spliced MP4 with matching `-r 30 -video_track_timescale 15360 -pix_fmt yuv420p -crf 17` and forward slashes `/` inside `concat.txt`.
  - Verify final MP4 with `ffprobe -select_streams v:0 -count_frames` (`nb_read_frames == DUR * 30`) and check PTS continuity across every splice seam (`-read_intervals 30.85%31.20 -show_entries frame=pts_time`).
  - Always extract a **24-frame final QA sheet straight from the rendered MP4** and inspect visually via `read_file`.
