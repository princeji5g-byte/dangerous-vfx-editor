---
name: dangerous-vfx-editor
description: >-
  Elite high-impact Reels, Stories, Shorts, and promo video editing engine built from analyzing 117 real VFX/editing videos across 10 pro disciplines plus all battle-tested production lessons (narrative couple montage, photoreal music beat-drop reel, and dark-luxury promo Story).
  Covers diagonal blade slashes, 4-quadrant X-shatter splits, pixel-melt datamosh, diagonal RGB glitch, haunted eye flash & 1-frame invert hits, counter-scrolling diagonal face matrices, 3D-perspective floating UI/photo slabs, velocity ramping, dark-luxury obsidian/gold/teal color grading, 9:16 safe cropping & limb-safe cutout rules, aggressive phonk/808 audio selection & mastering, and parallel AI asset orchestration (built-in image-generator + Gemini Web + ChatGPT Web + headless Chrome CDP + yt-dlp + rembg).
  Use whenever asked for a dangerous edit, haunted/dark/phonk reel, aggressive transition promo, Instagram/WhatsApp Story ad, music-synced beat edit, or multi-layer photoreal VFX montage.
---

# Dangerous VFX Editor (Dark Luxury · Phonk · Haunted Cinema)

Production engineering playbook synthesized from **117 indexed VFX/editing videos** across 10 categories ([80_plus_video_catalog.md](./references/80_plus_video_catalog.md)), technical AE/Resolve breakdowns, and **59 turns of real production feedback** ([ai_pipeline_and_lessons.md](./references/ai_pipeline_and_lessons.md)).

## Routing: When to Use This Skill
- **Use `dangerous-vfx-editor`:** Dark phonk edits, aggressive promo/Story reels (`9:16`), music beat-drop edits, haunted/scary/glitch reels, SaaS/portfolio/agency trailer intros, multi-layer face-transition montages.
- **Use a documentary/explainer workflow instead:** Calm YPP-safe Hindi/English documentary Shorts (`45–55s`), `16:9` long-form documentaries (`6–12 min`), or news/history explainers with voiceover captions.

## Hardware & Output Defaults (Cross-Platform)
- **Specs:** Mid-range laptop baseline (`6C/12T` CPU, `8 GB` RAM), Python `3.12` (`cv2`, `numpy`, `scipy`, `PIL`, `rembg`, `websockets`), FFmpeg `9.0.1`, Chrome/Edge.
- **Project Location:** Always store user projects in `<WORKSPACE>/<project-name>\` with `src\`, `assets\`, `cutouts\`, `bgs\`, `qa\`.
- **Never Permanently Delete:** Move discarded user files to the OS Recycle Bin / Trash / Trash — never force-delete user assets.
- **Encode Master (`9:16` vertical Story/Reel):**
  - `1080×1920`, `30 fps` CFR (`-r 30 -video_track_timescale 15360`), `libx264 -preset veryfast -crf 17 -pix_fmt yuv420p` (or `h264_amf` when encoding pure FFmpeg passes).
  - Audio: `aac -b:a 192k`, `48000 Hz` stereo, `-movflags +faststart`.
  - Story duration sweet spot: **`28–34s`** (fits WhatsApp Status `≤30s`, IG Story, FB Story, Shorts); music reels max **`58s`** for Shorts.
- **Render Speed Rule:** Keep lazy image sequence cache (`max 90` frames) keyed by **full absolute file path** (`seq_list[idx]`), never truncated prefixes. Expect `~0.4–0.6 s/frame` CPU (`~5–9 min` for `900–1,020` frames).

## 12 Non-Negotiable Quality Laws (Learned From Real Failures)
1. **ZERO Cheap Templates:** Never draw L-bracket HUD ticks, thin diagonal split divider bars, white-border Polaroid cover-flow cards, diamond cutouts, or hard gold-bordered eye-band boxes ("range bars"). Use full-bleed motion, lighting-matched shallow-DOF cutouts, razor laser-blade slashes, and 3D-perspective angled slabs (`4px` metallic rim).
2. **100% Locked Real Face & Zero Synthetic Expressions:** When editing a real person, keep their exact real face constant across every scene. Never warp/synthesize expressions, never paste mismatched heads, and never switch styles (e.g., cartoon/sketch) unless explicitly requested.
3. **ZERO Chopped or Floating Limbs:** Before using a `rembg` cutout, visually verify `CUTOUTS_QA.jpg`. If hands/legs are clipped off a railing/furniture (`R07` balcony) or face alpha is translucent on dark BG (`R12` banquet), **retire the cutout** and use the **FULL photo** instead.
4. **Never Stack Two Faces Center-On-Center:** Never place a foreground person cutout directly over a background photo that also contains a person's face (`R09` behind `C02` = double-head defect). Use **faceless** B-roll (`B01–B07`, storm stallion, fire dragon) behind cutouts.
5. **1:1 Aspect Ratio Always:** Never stretch crops non-uniformly (e.g., `R08[430:1110]` stretched to `1080×1920` turned burning eyes into fuzzy forehead). Composite crops at `1:1` aspect ratio centered on exact anatomical coordinates (irises, jawline, shoulders).
6. **Real Painted/Photo Backgrounds Only:** Never fake ocean lines, bokeh blocks, sunbursts, noise fire, or HTML-looking rectangles behind real subjects. Use AI-generated 2K plates or real photographed plates matched to subject depth-of-field (`GaussianBlur 21–27px`).
7. **Eliminate Corner Watermarks & Bad AI Text:** Always crop bottom-right **`15%` (`trim_br=0.15`)** on Gemini Web images to remove sparkles. Never reuse AI-generated video clips that contain garbled typography (`"GarbledBrand"`, `"BrokenCTA"`).
8. **Respect Story Meaning & Tone:** Match imagery to living/emotional intent (never use funeral-pyre bonfire imagery for a living soldier). Match typography/palette to brand identity (`index.html` gold `#D4AF37` + obsidian `#050505` + cyan `#00D4FF`).
9. **Verify Font Glyphs Before Rendering:** Never assume `Impact.ttf` or `Orbitron.ttf` contain `₹`, `→`, or emojis (missing glyphs render as `□` or blank). Render `RS.1K+ | RS.5K+ | RS.50K+` and `TO` (or verify inside `--preview` contact sheet).
10. **Audio Must Hit Hard & Stay Unmuted:** For business/promo Stories, prioritize **No-Copyright aggressive dark phonk** (e.g., `Sombra Cae`, ratio `subbass/rms >= 0.75`, silence-to-drop contrast) mastered to **`-13.5 LUFS`, `TP -1.0 dBTP`**. Always build a `30 fps` per-frame `bass_30` envelope so shakes, zooms, glows, and glitches breathe directly with the 808.
11. **Zero Subtitles Unless Requested:** Keep music/cinema reels subtitle-free; use sparse `1–3` word kinetic Orbitron impact labels only on commercial/promo Stories.
12. **Mandatory Pre-QA + Boundary Test + Post-MP4 Visual QA:**
    - Run `--preview` (`22–24` frame sheet spanning EVERY act/text/crop) and inspect via `read_file`.
    - Run `--check` across ALL exact transition boundary frames (`u=0.0` catches `cv2.resize(..., (0,0))` crashes).
    - After final render, run `ffprobe` (`nb_read_frames`, `duration`, `pix_fmt`, audio rate) + extract a **24-frame sheet straight from the rendered MP4** and inspect via `read_file` before delivering.

## 10-Discipline VFX Architecture (Synthesized From 117 Videos)

| # | Discipline | Core Pro Technique | Exact Code Function ([vfx_numpy_cookbook.md](./references/vfx_numpy_cookbook.md)) |
|---|---|---|---|
| 1 | **Diagonal Blade / Time-Slice** | `±34°` exponential-snap wipe (`2–4` frames) + glowing blade seam + aligned directional blur | `diagonal_slash_wipe`, `directional_angle_blur` |
| 2 | **4-Quadrant Shatter** | Crossing `X` scissor masks blasting 4 shards outward with blazing core flash + radial zoom blur | `x_shatter_split` |
| 3 | **Velocity Ramping & Recoil** | `0.22–0.28×` slow-mo tension → `4×` exponential snap into beat (`p = 1 - (1-u)^4`) + `bass^1.8` high-freq recoil shake | `velocity_ramp`, `ease_exp_snap`, `shake_xy` |
| 4 | **Haunted / Horror Dark Hits** | 1–2 frame high-contrast inverted flash (never muddy midtones), targeted iris eye glow (`0.18–0.85`), CRT scanlines | `haunted_invert_flash`, `haunted_eye_flash`, `SCANLINES` |
| 5 | **Datamosh / RGB / CRT Glitch** | Horizontal strip shear dragging outgoing pixels into incoming frame + diagonal R/B offset + random row slices | `pixel_melt_datamosh`, `diagonal_rgb_glitch` |
| 6 | **Rotoscoping, Cutouts & Rim Match** | `rembg` (`u2netp.onnx` `4.36 MB`, never `168 MB` timeout) + threshold alpha cleanup + drop shadow + lighting-matched rim (`0.22–0.28` indoors, `0.48–0.62` fire/storm) | `load_cut`, `anchor_cut` |
| 7 | **Cropping, Framing & 9:16 Safe Zones** | Center axis eyes at `25–35%` top (`y≈480–670` on `1920`), `10–15%` headroom, avoid bottom `20–25%` UI zone for critical text/CTA, `1:1` aspect sky double-exposures | `fit_cover`, `render_sky_eyes_balcony` |
| 8 | **3D Slabs & Multi-Lane Matrices** | Perspective-warped floating UI/photo slabs (`4px` gold/cyan metallic border) + 3- & 4-lane counter-scrolling `±28°` diagonal face ribbons | `place_slab_3d`, `diagonal_ribbon_matrix`, `kaleidoscope_4way` |
| 9 | **Dark-Luxury Color & Analog Polish** | Obsidian crushed blacks (`crush=8–18`), cool teal shadow lift / warm gold highlights, shadow-floor mono flash (`clip(..., 8, 255)`), anamorphic flare, fine half-res film grain, radial vignette | `grade_imperial`, `mono_chrome_hit`, `add_anamorphic_flare` |
| 10 | **Sound Design & B-P-T Drop Sync** | **Buildup** (vacuum/riser, `3–5` frame pre-lap) → **Peak** (sharp transient + mono sub `<100 Hz` + visual X-shatter) → **Tail** (decay/fade `1.3s`); `loudnorm=-13.5 LUFS` | `master_audio_and_beats` |

## The Proven 6-Act "Dangerous Edit" Timeline Blueprint
1. **ACT 0 — Hook (`0–12%`):** High-energy motion plate (stallion/storm/hero shot) → `+34°` slash → brand/subject reveal → monster/energy teaser.
2. **ACT 1 — Vacuum #1 Suspense (`12–20%`):** Audio bass drops near `0.00–0.05` → slow-mo tension lock (sunglasses turn / macro eyes) → growing molten **diagonal laser crack** + CRT scanlines.
3. **ACT 2 — Nuclear Drop #1 (`20–39%`):** **4-quadrant X-shatter + 1–2f invert flash + datamosh** → rapid kick-synced diagonal blade & cutout morph cuts alternating `+34°` / `-34°`.
4. **ACT 3 — Hero Showcase / 3D Slabs (`39–56%`):** Perspective-warped 3D UI/movie-still slabs gliding over blurred energy plates → full-bleed anchor shot (banquet / sky double-exposure eyes).
5. **ACT 4 — Matrix Escalation (`56–70%`):** 3-lane (`+28°`) counter-scrolling diagonal face matrix → optional Vacuum #2 twin X-laser charge.
6. **ACT 5/6 — Peak Drop #2 & Finale (`70–100%`):** Cyan/gold **X-shatter** → 4-way kaleidoscope → 4-lane (`-28°`) shutter matrix → half-beat blitz → clean CTA/poster lock + `1.3s` audio/visual fade.

## Multi-Tool AI Orchestration Quick Guide (Full Details: [ai_pipeline_and_lessons.md](./references/ai_pipeline_and_lessons.md))
- **Built-in `image-generator`:** Primary tool for **face-locked hero stills** (always pass user reference photo + photoreal ARRI/DSLR prompt; retry transient `HTTP 503`; stop on `HTTP 429` quota cooldown and route B-roll elsewhere).
- **Gemini Web (`browser` subagent):** Use strictly for **text-to-image faceless 2K B-roll** (`setInputFiles` is blocked on auth hosts!). Download full-res via `https://lh3.googleusercontent.com/...=d?authuser=<N>` or `=s0-d?authuser=<N>` when Download button fails to persist; always apply `trim_br=0.15`.
- **ChatGPT Web (`browser` subagent):** Parallel faceless B-roll generator & fallback when Gemini or built-in hits quota; verify login state before dispatching (Free tier has daily cap).
- **Headless Chrome CDP (`websockets`):** Capture real pixel-crisp `1080×1920` mobile (`540×960 @ DPR 2`) and `1440×900` desktop website screenshots straight from local HTML/live URLs.
- **`yt-dlp`:** Use default `visionos` fallback when `403` / `Only images` hits; always prefer `(No Copyright)` phonk/trailer tracks for commercial Stories.
- **`rembg` (`u2netp`):** Fast `4.36 MB` cutout model (`17s` for 10 photos); visually QA every cutout before compositing.

## Complete Named Effects, VFX & Transitions Index (38 Techniques)
Full step-by-step AE / CapCut / Resolve / Python recipes, frame counts, stacking combos & mistakes: **[effects_transitions_encyclopedia.md](./references/effects_transitions_encyclopedia.md)**

- **Slash / Wipe / Shatter (1–7):** `Diagonal Blade Slash Wipe`, `4-Quadrant X-Shatter Split`, `Diagonal Laser Crack Charge`, `Dual Diagonal Split Showcase`, `Match-Cut Whip Pan`, `Luma / Sky Double-Exposure Wipe`, `Hard Beat Cut / Strobe Cut`
- **Velocity / Time / Camera (8–14):** `Velocity Speed Ramp`, `Bass-Driven Zoom Pump`, `Damped Recoil Shake`, `4-Tap Radial Zoom Blur`, `Directional Angle Motion Blur`, `Dutch-Angle Snap Roll`, `Frame-Sequence Turnaround Scrub`
- **Haunted / Horror / Flash (15–18):** `1-Frame Haunted Invert Flash`, `Targeted Haunted Eye Flash`, `Warm/Cool Silver-Mono Impact Flash` (shadow floor `8–10`), `Glitch Flicker & Posterize Stutter`
- **Datamosh / Glitch / CRT (19–22):** `Pixel-Melt Datamosh`, `Diagonal RGB Split / Chromatic Aberration`, `Horizontal CRT Slice Roll`, `CRT Scanline Overlay`
- **Cutout / Depth / Matrices (23–28):** `Shallow-DOF Parallax Cutout Anchor`, `3-Lane Counter-Scrolling Diagonal Face Matrix (+28°)`, `4-Lane Hyper-Shutter Diagonal Matrix (-28°)`, `4-Way Mirror Kaleidoscope`, `Floating 3D-Perspective UI/Movie-Still Slab`, `Dual Vertical Filmstrip Border Frame`
- **Color / Light / Typography / Audio (29–38):** `Obsidian / Teal / Champagne-Gold Grade`, `Analog Highlight Halation & Deep Glow`, `Anamorphic Horizontal Lens Flare Sweep`, `Depth Bokeh Snow / Fire Embers`, `Half-Res 35mm Film Grain + Vignette`, `Glowing Transparent Brand Logo Reveal`, `Kinetic Anti-Aliased Orbitron/Syne Typography + Scrim`, `Pre-Lap Audio Riser + Vacuum Drop Combo`, `Shadow-Preserving Screen Double Exposure`, `Subtle Slow Push/Pull Ending Fade`

## 12 Cropping, Framing & Masking Styles (Quick Index)
Full pixel maps, `16:9 → 9:16` rules, `rembg u2netp` protocol & rim-light tables: **[cropping_framing_masking_guide.md](./references/cropping_framing_masking_guide.md)**

1. `Center-Axis Vertical Portrait` (`eyes y=480..670`, `10–15%` headroom)
2. `Aspect-Preserving Cover Crop (fit_cover)` (never raw-stretch!)
3. `Extreme Macro Eye Crop` (`irises y=720..820`)
4. `1:1 Sky Double-Exposure Band` (native scale, `irises y=395`, feathered oval)
5. `Full-Body Flush-Bottom Anchor` (`bottom_y=H`, zero floating torsos)
6. `Full-Scene Limb-Safe Preserve` (retire `C07`/`C12`-type bad cutouts)
7. `Rule-of-Thirds Upper Power-Line` (`y=560..640` / CTA `1280..1460`)
8. `Over-the-Shoulder / Back-View Horizon` (sky `y=0..680`)
9. `Triptych / 3-Slice Vertical 1:1 Strip`
10. `Diagonal Ribbon Slice (±28°)` (keep eyes inside band)
11. `3D-Perspective Floating Slab Frame` (`4px` metallic border, zero white Polaroids)
12. `Corner-Watermark & Source-Edge Trim` (`trim_br=0.15` on Gemini Web)

## Deep References
- [effects_transitions_encyclopedia.md](./references/effects_transitions_encyclopedia.md) — **38 named effects, VFX & transitions** with exact names, frame timing (`30`/`60 fps`), NLE/AE + CapCut + Python steps, stack combos, and don'ts.
- [cropping_framing_masking_guide.md](./references/cropping_framing_masking_guide.md) — **12 cropping & framing styles**, `9:16` platform safe-zone map, `16:9 → 9:16` rules, `rembg` cutout QA, rim-light tables & glyph safety.
- [vfx_numpy_cookbook.md](./references/vfx_numpy_cookbook.md) — Complete verified Python/OpenCV/NumPy/FFmpeg implementations of every VFX, cropping, logo-keying, audio-envelope, and QA function.
- [ai_pipeline_and_lessons.md](./references/ai_pipeline_and_lessons.md) — Exact ChatGPT/Gemini/`image-generator`/CDP/`yt-dlp` workflows + complete chronological error/fix log from production testing.
- [80_plus_video_catalog.md](./references/80_plus_video_catalog.md) — Full indexed catalog of **117 real VFX/editing videos** across 10 categories with top-10 verified descriptions and takeaways.
