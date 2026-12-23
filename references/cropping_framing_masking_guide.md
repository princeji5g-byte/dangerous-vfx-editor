# Cropping, Framing, Cutout, Masking & Safe-Zone Manual

Exact pixel rules for **`1080×1920` (`9:16` Reels/Stories/Shorts)**, **`1280×720` (`16:9` HD)**, and **`1920×1080` (`16:9` Full HD)** — covering all **12 Cropping Styles**, cutout hygiene, rim lighting, and typography safe zones.

---

## 1. The 12 Named Cropping & Framing Styles

| # | Cropping Style | Exact Dimensions / Ratio | Eye-Line / Anchor | When to Use | Exact Rule / Pitfall |
|---|---|---|---|---|---|
| 1 | **Center-Axis Vertical Portrait** | `1080×1920` (`9:16`) | Eyes at `y = 480..670` (`25–35%` top); headroom `10–15%` (`190–285px`) | Hero shots, talking head, luxury fashion cuts (`R02`, `R05`, `R10`) | Unlike `16:9`, center subject horizontally (`x = 540`) rather than extreme side thirds. |
| 2 | **Aspect-Preserving Cover Crop (`fit_cover`)** | `s = max(tw/iw, th/ih)` | Centered crop box `(nw-tw)//2, (nh-th)//2` | Loading any landscape/square photo into `9:16` | **NEVER** use raw `cv2.resize(img, (W, H))` on mismatched ratios — causes stretched/squished faces! |
| 3 | **Extreme Macro Eye Crop** | `1080×1920` face fills `85–100%` width | Irises at `y ≈ 720..820` (`~40%` top) | Pre-drop suspense, haunted eye flash, bass vacuums (`R08`) | Keep eyebrows, both irises, nose bridge & upper lips visible; never crop right across pupils. |
| 4 | **1:1 Sky Double-Exposure Band** | Native `1:1` strip (e.g. `680×1080` from `R08[450:1130]`) | Paste **without stretching** so irises land at `y = 395` in sky | Theatrical movie-poster sky eyes above back-view subject (`R07`) | Feather oval mask (`rx=465, ry=195`) + fade cleanly before `y=680` domes/hair. **Zero hard rectangular boxes!** |
| 5 | **Full-Body Flush-Bottom Anchor** | Cutout bottom edge locked at `y = H` (`1920`) | `cx = 540` (± slide offset `160px` on entry) | Cutouts over blurred DOF B-roll (`C01`, `C02`, `C05`, `C09`, `C10`, `C11`) | Ground torso bottom flush to screen bottom so body never "floats" mid-air! |
| 6 | **Full-Scene Limb-Safe Preserve** | Full un-cut frame (`1080×1920`) | Natural hands/feet/props intact | Subjects gripping railings (`R07`), resting hands on tables (`R12`), wide action | **Retire any `rembg` cutout** that clips sleeves, fingers, or legs off furniture! |
| 7 | **Rule-of-Thirds Upper Power-Line** | Grid at `y=640, 1280` / `x=360, 720` | Eyes/logo on `y=560..640`; headline/CTA on `y=1280..1460` | Commercial Story reveals & finale CTA lock | Leaves middle breathing space for visual focal anchor. |
| 8 | **Over-the-Shoulder / Back-View Horizon** | `1080×1920` full frame | Subject back centered `y=760..1920`; horizon/sky `y=0..680` | Openings, contemplative scenes, finale pull-backs (`R07`) | Reserve upper `35%` sky for fireworks, lighting, or double-exposure eyes. |
| 9 | **Triptych / 3-Slice Vertical `1:1` Strip** | Each column `360×1920` (Wait: slice **centered `360px` band** OR `640px` square-ratio height) | Aspect ratio matched `1:1` per slice! | Split showcases (`R01 | R02 | R05`) | Check slice `iw/ih` matches slot `tw/th`! Never squash a `9:16` full image into a `1:3` skinny column without re-cropping horizontally (`crop_center_w`). |
| 10 | **Diagonal Ribbon Slice (`±28°`)** | `3` or `4` bands spanning `dcoord ∈ [-1120, +1120]` | Pre-zoom `1.12–1.20×` so eyes stay inside ribbon band | Counter-scrolling face matrices (`Act 4`, `Act 5`) | Shift `dx` slightly on macro eyes so ribbons frame iris/lip cleanly, not blank forehead/wall. |
| 11 | **3D-Perspective Floating Slab Frame** | Target width `480–760px` (mobile UI `480–600`, desktop UI `900–960`) | Centered `cx=320/760` paired or `cx=540` solo, `cy=590..1130` | Website/app UI intros (`desk_hero`, `mob_pricing`) & dual movie-still showcases | Always preserve native UI aspect (`nh = nw * uh / uw`), add `4px` gold/cyan border + soft shadow. |
| 12 | **Corner-Watermark & Source-Edge Trim** | `trim_br = 0.15` (Gemini) / `4px` left crop (blue border) | Pre-crop **BEFORE** `fit_cover`! | ALL Gemini Web downloads & phone screenshots with status-bar/edge lines | Never rely on blur/vignette to hide corner sparkles — physically crop them out first! |

---

## 2. `9:16` Platform Safe Zones Map (`1080×1920`)

```
y = 0 ──────────────────────────  TOP DANGER (0–190 px / ~10%)
      Back arrows, Story progress bar, profile pill, "Shorts" header
y = 190 ────────────────────────  HEADROOM / LOGO ZONE (190–560 px)
      Best spot for: hair headroom (10-15%), glowing brand crown logo
y = 480–670 ────────────────────  VERTICAL EYE-LINE (25–35% from top)
      Anchor portrait eyes, macro focus, upper-third focal interest
y = 670–1380 ───────────────────  CORE HERO ZONE (100% unobstructed)
      Best spot for: faces, hands, 3D UI slabs, diagonal slash center
      (Keep right edge x > 920 clear of IG/Shorts like/comment/share rail!)
y = 1380–1520 ──────────────────  LOWER THIRD CTA / SHORT TITLE ZONE
      Safe for bold Orbitron CTA / URL / phone inside dark scrim
y = 1520–1920 ──────────────────  BOTTOM DANGER (last ~20–25%)
      Caption handle, audio ticker, "Send message" / Reply bar, swipe-up!
```

*Horizontal rule:* Keep essential text, URLs, and faces inside **`x = 120..920`** (`74%` central width).

---

## 3. Converting `16:9` → `9:16` Without Chopping Subjects
1. **Center-Lock Check:** Never blind-crop center if the subject stands at `x=35%` or `x=70%` in the `16:9` source. Offset `x0` to track subject nose/eyes (`dx = (subject_x - 0.5)`).
2. **Avoid "Auto-Reframe" Head Chopping:** Inspect at least 3 timestamps (start, mid, end) of every moving pan/turnaround (`horizontal_frames` → `faq_frames`). Ensure headroom stays `10–15%` throughout the pan.
3. **When Too Wide (`16:9` Group / Website Desktop):** Do **NOT** force a `16:9` desktop website crop to fill `1080×1920` edge-to-edge (chops navigation & headlines!). Present it instead as a **3D-perspective floating UI slab** (`target_w=920–960`) layered over a blurred matching atmospheric background (`desk_hero` over `dragon_frames`!).
4. **Tighten Bounding Boxes for Logos:** Remove white/off-white background first → compute `ys, xs = np.where(alpha > 25)` → crop with `10–12px` pad → scale strictly by width ratio `sc = target_w / lw`.

---

## 4. Cutout & Masking Quality Protocol (`rembg` + Manual Audit)

### Step-by-Step Batch Cutout (`u2netp` — Fast & Reliable)
```python
from rembg import remove, new_session
from PIL import Image
sess = new_session("u2netp")  # 4.36 MB (avoid 168 MB u2net_human_seg download timeout!)
Image.open(src).convert("RGB").save("tmp.png")
remove(Image.open(src).convert("RGB"), session=sess).save(out_rgba)
```
1. **Tighten Halo Fringe:**
   `alpha = np.clip((alpha.astype(float32) - 24) * 1.16, 0, 255)` (strips faint `1–20` misty halos around hair!).
2. **Visually Audit EVERY Cutout on Dark Obsidian `(10,12,18)` (`CUTOUTS_QA.jpg`):**
   - **PASS (`use cutout`):** Crisp hair silhouette, solid `alpha ≈ 255` across face/chest, full intact sleeves/hands/torso (`C01`, `C02`, `C05`, `C09`, `C10`, `C11`, `SH_FRONT`, `SH_TOUCH`, `SH_SIDE`).
   - **FAIL (`retire cutout -> use FULL photo`):** Missing hands/arms cut off railing (`C07`), missing legs below sofa, **translucent face on dark background (`C12`)**, or blocky jagged halo.
3. **Always Match Lighting on Composite:**
   - **Drop shadow:** Gaussian blur alpha `(25, 25), sigma=9`, offset `(+14x, +16y)`, darken background `0.54–0.56`.
   - **Rim light:** Dilate alpha `(7×7)` minus original alpha, blur `(9, 9), sigma=2.8`, add environment color (`GOLD_LT` fire, `CYAN` neon/lightning, cool blue snow). Strength: **`0.22–0.28` indoors**, **`0.32–0.38` snow**, **`0.48–0.62` fire/storm**.
   - **Tint match:** Multiply cutout RGB slightly toward scene ambient (`[0.94, 0.98, 1.05]` snow, `[1.00, 0.96, 0.90]` warm Versailles, `[1.06, 0.96, 0.94]` crimson stage).
4. **NO Double-Head Collisions:** Never put a foreground cutout over a background photo that contains ANY human face. Always pair cutouts with **faceless** blurred plates (`B01–B07`, `hero_frames`, `dragon_frames`).

---

## 5. Typography, Scrim & Contrast Safety Checklist
- **Font Hierarchy:**
  - *Tech / Dark Luxury Promo:* `Orbitron` ExtraBold (`800` weight axis) headlines, `Syne` / `Bahnschrift` URLs & subtitles, `Segoe UI Bold` clean tags.
  - *Avoid blind `₹` / `→` in `Impact.ttf` / `Orbitron.ttf`:* Render `RS.1K+ | RS.5K+ | RS.50K+` and `TO` (or verify inside `--preview`!).
- **Min Sizes (`1080×1920` phone legibility):** Headlines `50–84px`, URLs `36–42px`, sub-tags `31–36px`.
- **Contrast:** Always back white/gold text with a soft rounded dark scrim (`rgba(4,6,12, 0.44..0.72)`) + `(4,5)` black drop shadow + `14px` colored glow pass, leaving **`>= 40px` horizontal inner padding** inside the scrim.
- **Zero Text Overlap on Logos:** Never float a brand logo directly over busy website hero headlines — dim (`48%`) + blur (`21px`) the background screenshot first!
