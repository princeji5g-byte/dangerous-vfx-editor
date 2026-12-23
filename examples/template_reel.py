"""Minimal runnable starter reel using the Dangerous VFX Editor cookbook engines.

Usage:
  python examples/template_reel.py --hero hero.jpg --bg bg.jpg --audio track.wav --out reel.mp4 --preview
  python examples/template_reel.py --hero hero.jpg --bg bg.jpg --audio track.wav --out reel.mp4 --check
  python examples/template_reel.py --hero hero.jpg --bg bg.jpg --audio track.wav --out reel.mp4
"""
import argparse
import math
import os
import subprocess
import sys
import wave
import cv2
import numpy as np
import scipy.signal as sig
from PIL import Image

W, H = 1080, 1920
FPS = 30
GOLD_LT = (252, 226, 146)
CYAN = (0, 212, 255)
CRIMSON = (255, 38, 62)

yy, xx = np.mgrid[:H, :W].astype(np.float32)
xn = (xx - W * 0.5) / (W * 0.5)
yn = (yy - H * 0.5) / (H * 0.5)
DIAG_POS = xx * math.cos(math.radians(34)) + yy * math.sin(math.radians(34))
DIAG_POS_N = (DIAG_POS - DIAG_POS.min()) / (DIAG_POS.max() - DIAG_POS.min() + 1e-6)
DIAG_MID_POS = xn * math.cos(math.radians(34)) + yn * math.sin(math.radians(34))
DIAG_MID_NEG = xn * math.cos(math.radians(-34)) + yn * math.sin(math.radians(-34))
rv = np.hypot((xx - W * 0.5) / (W * 0.62), (yy - H * 0.5) / (H * 0.60))
VIG = np.clip(1.0 - 0.35 * (rv ** 2), 0.28, 1.0)[:, :, None]


def fit_cover(rgb, tw=W, th=H):
    ih, iw = rgb.shape[:2]
    s = max(tw / iw, th / ih)
    nw, nh = max(tw, int(iw * s) + 2), max(th, int(ih * s) + 2)
    r = cv2.resize(rgb, (nw, nh), interpolation=cv2.INTER_CUBIC)
    x0, y0 = (nw - tw) // 2, (nh - th) // 2
    return r[y0:y0 + th, x0:x0 + tw].copy()


def load_rgb(path, trim_br=0.0):
    arr = np.array(Image.open(path).convert("RGB"))
    if trim_br > 0:
        h, w = arr.shape[:2]
        arr = arr[:int(h * (1.0 - trim_br)), :int(w * (1.0 - trim_br))]
    return fit_cover(arr, W, H)


def ease_exp_snap(u):
    u = max(0.0, min(1.0, u))
    return 1.0 - (1.0 - u) ** 4


def velocity_ramp(u):
    u = max(0.0, min(1.0, u))
    return 0.22 * (u / 0.68) if u < 0.68 else 0.22 + 0.78 * (((u - 0.68) / 0.32) ** 2.9)


def zoom_pan(rgb, z=1.0, dx=0.0, dy=0.0):
    z = max(1.0, float(z))
    nw, nh = int(W * z), int(H * z)
    r = cv2.resize(rgb, (nw, nh), interpolation=cv2.INTER_LINEAR)
    x0 = int(np.clip((nw - W) * (0.5 + dx), 0, nw - W))
    y0 = int(np.clip((nh - H) * (0.5 + dy), 0, nh - H))
    return r[y0:y0 + H, x0:x0 + W].copy()


def diagonal_slash_wipe(a, b, u, glow_col=CYAN, edge_w=0.014):
    p = ease_exp_snap(u)
    edge = p * 1.16 - 0.08
    mask = np.clip((edge - DIAG_POS_N) / 0.010, 0.0, 1.0)[:, :, None]
    out = a.astype(np.float32) * (1.0 - mask) + b.astype(np.float32) * mask
    line = np.exp(-(((DIAG_POS_N - edge) / edge_w) ** 2))[:, :, None]
    core = np.exp(-(((DIAG_POS_N - edge) / (edge_w * 0.28)) ** 2))[:, :, None]
    out += line * np.array(glow_col, np.float32)[None, None, :] * 1.15 * (1.0 - 0.35 * u) + core * 245.0 * (1.0 - 0.25 * u)
    return np.clip(out, 0, 255).astype(np.uint8)


def x_shatter_split(a, b, u, glow_col=GOLD_LT):
    p = ease_exp_snap(u)
    shift = int(p * 340)
    quads = [
        ((DIAG_MID_POS >= 0) & (DIAG_MID_NEG >= 0), shift, 0),
        ((DIAG_MID_POS < 0) & (DIAG_MID_NEG < 0), -shift, 0),
        ((DIAG_MID_POS >= 0) & (DIAG_MID_NEG < 0), 0, shift),
        ((DIAG_MID_POS < 0) & (DIAG_MID_NEG >= 0), 0, -shift),
    ]
    out = b.astype(np.float32).copy()
    alpha = max(0.0, 1.0 - p * 1.12)
    if alpha > 0.02:
        af = a.astype(np.float32)
        for m, dx, dy in quads:
            mtx = np.float32([[1, 0, dx], [0, 1, dy]])
            ms = cv2.warpAffine(m.astype(np.uint8), mtx, (W, H), flags=cv2.INTER_NEAREST)[:, :, None].astype(np.float32) * alpha
            out = out * (1.0 - ms) + cv2.warpAffine(af, mtx, (W, H), flags=cv2.INTER_LINEAR) * ms
    fl = max(0.0, 1.0 - u * 1.35)
    bx = np.clip(np.exp(-((DIAG_MID_POS / 0.012) ** 2)) + np.exp(-((DIAG_MID_NEG / 0.012) ** 2)), 0, 1.5)[:, :, None] * fl
    out += bx * np.array(glow_col, np.float32)[None, None, :] * 1.25 + np.clip(bx - 0.35, 0, 1) * 235.0
    return np.clip(out, 0, 255).astype(np.uint8)


def diagonal_rgb_glitch(rgb, px=10):
    if px <= 0:
        return rgb
    o = rgb.copy()
    p = int(px)
    o[:, :, 0] = np.roll(np.roll(rgb[:, :, 0], p, axis=1), -p // 2, axis=0)
    o[:, :, 2] = np.roll(np.roll(rgb[:, :, 2], -p, axis=1), p // 2, axis=0)
    return o


def haunted_invert_flash(rgb, strength=0.82, tint=GOLD_LT):
    g = cv2.cvtColor(rgb, cv2.COLOR_RGB2GRAY).astype(np.float32)
    inv = np.clip((255.0 - g - 95.0) * 1.62 + 128.0, 0, 255)
    fl = np.dstack([np.clip(inv * tint[c] / 255.0, 0, 255) for c in range(3)])
    return np.clip(rgb.astype(np.float32) * (1.0 - strength) + fl * strength, 0, 255).astype(np.uint8)


def compute_bass_envelope(audio_path, n_frames):
    tmp_mono = audio_path + ".mono_tmp.wav"
    subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", audio_path, "-ac", "1", "-ar", "44100", tmp_mono], check=True)
    with wave.open(tmp_mono, "rb") as wf:
        sr = wf.getframerate()
        raw = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32) / 32768.0
    os.remove(tmp_mono)
    sos = sig.butter(4, [35, 130], "bandpass", fs=sr, output="sos")
    low = sig.sosfiltfilt(sos, raw)
    vals = [float(np.sqrt(np.mean(low[int(f * sr / FPS):min(len(low), int((f + 1) * sr / FPS))] ** 2))) for f in range(n_frames)]
    bmax = max(vals) + 1e-6
    return [v / bmax for v in vals]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hero", required=True, help="Path to hero portrait image")
    ap.add_argument("--bg", required=True, help="Path to faceless background image")
    ap.add_argument("--audio", required=True, help="Path to audio file (wav/mp3/webm)")
    ap.add_argument("--out", default="reel_out.mp4", help="Output MP4 path")
    ap.add_argument("--dur", type=float, default=6.0, help="Duration in seconds")
    ap.add_argument("--trim-br", type=float, default=0.0, help="Bottom-right watermark crop (use 0.15 for Gemini Web)")
    ap.add_argument("--preview", action="store_true", help="Save 3x3 QA contact sheet instead of encoding MP4")
    ap.add_argument("--check", action="store_true", help="Assert boundary frames render cleanly")
    args = ap.parse_args()

    n_frames = max(60, int(args.dur * FPS))
    hero = load_rgb(args.hero)
    bg = load_rgb(args.bg, trim_br=args.trim_br)
    bass = compute_bass_envelope(args.audio, n_frames) if os.path.exists(args.audio) else [0.5] * n_frames
    rng = np.random.default_rng(42)
    grain = [cv2.resize(rng.normal(0, 3.6, (H // 2, W // 2, 1)).astype(np.float32), (W, H))[:, :, None] for _ in range(4)]

    def render_frame(f):
        t = f / float(FPS)
        b = bass[min(len(bass) - 1, f)]
        sx = math.sin(t * 140.0) * 16.0 * (b ** 1.8) / W
        sy = math.cos(t * 116.0) * 12.0 * (b ** 1.8) / H
        if t < 2.0:
            u = t / 2.0
            fr = zoom_pan(bg, 1.04 + velocity_ramp(u) * 0.16 + b * 0.05, dx=sx, dy=sy)
        elif t < 4.0:
            u = (t - 2.0) / 2.0
            cur = zoom_pan(hero, 1.04 + u * 0.14 + b * 0.06, dx=sx, dy=sy)
            fr = diagonal_slash_wipe(bg, cur, u / 0.18, glow_col=CYAN) if u < 0.18 else cur
        else:
            u = (t - 4.0) / max(0.5, args.dur - 4.0)
            cur = zoom_pan(bg, 1.08 + u * 0.12 + b * 0.07, dx=sx, dy=sy)
            fr = x_shatter_split(hero, cur, u / 0.22, glow_col=GOLD_LT) if u < 0.22 else cur
            if t < 4.06:
                fr = haunted_invert_flash(fr, 0.85, CRIMSON)
        if b > 0.72:
            fr = diagonal_rgb_glitch(fr, 10)
        return np.clip(fr.astype(np.float32) * VIG + grain[f % 4], 0, 255).astype(np.uint8)

    if args.check:
        for fi in [0, 59, 60, 61, 119, 120, 121, n_frames - 1]:
            fi = min(n_frames - 1, max(0, fi))
            fr = render_frame(fi)
            assert fr.shape == (H, W, 3) and fr.dtype == np.uint8, (fi, fr.shape)
        print("BOUNDARY CHECK PASSED")
        sys.exit(0)

    if args.preview:
        idxs = np.linspace(0, n_frames - 1, 9, dtype=int)
        tiles = []
        for fi in idxs:
            sm = cv2.resize(render_frame(int(fi)), (270, 480), interpolation=cv2.INTER_AREA)
            bgr = cv2.cvtColor(sm, cv2.COLOR_RGB2BGR)
            cv2.putText(bgr, f"{fi/FPS:.2f}s", (10, 32), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 230, 255), 2)
            tiles.append(bgr)
        sheet = np.vstack([np.hstack(tiles[i:i + 3]) for i in range(0, 9, 3)])
        out_qa = os.path.splitext(args.out)[0] + "_preview_qa.jpg"
        cv2.imwrite(out_qa, sheet, [int(cv2.IMWRITE_JPEG_QUALITY), 92])
        print("SAVED PREVIEW:", out_qa)
        sys.exit(0)

    tmp_vid = args.out + ".raw.mp4"
    enc = subprocess.Popen(
        [
            "ffmpeg", "-y", "-v", "error",
            "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
            "-c:v", "libx264", "-preset", "veryfast", "-crf", "17", "-pix_fmt", "yuv420p", "-r", str(FPS),
            "-video_track_timescale", "15360", tmp_vid,
        ],
        stdin=subprocess.PIPE,
    )
    for f in range(n_frames):
        enc.stdin.write(render_frame(f).tobytes())
    enc.stdin.close()
    enc.wait()
    if enc.returncode != 0:
        raise RuntimeError(f"FFmpeg encode failed rc={enc.returncode}")

    subprocess.run(
        [
            "ffmpeg", "-y", "-v", "error", "-i", tmp_vid, "-t", f"{args.dur:.3f}", "-i", args.audio,
            "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac", "-b:a", "192k",
            "-af", f"afade=t=in:st=0:d=0.18,afade=t=out:st={max(0.1, args.dur - 1.2):.2f}:d=1.2",
            "-shortest", "-movflags", "+faststart", args.out,
        ],
        check=True,
    )
    os.remove(tmp_vid)
    print("DONE:", args.out)


if __name__ == "__main__":
    main()
