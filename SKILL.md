---
name: dangerous-vfx-editor
description: >-
  Anti-template high-impact Reels, Stories, Shorts, and promo video editing engine built from analyzing 117 real VFX/editing videos across 10 pro disciplines plus production post-mortems.
  Enforces a unique Creative DNA per video across 8 audio worlds (never repeating the same song), 8 color grading worlds (never defaulting to obsidian/gold/cyan), 6 distinct editing archetypes (one-take portal morph, editorial depth typography, analog thriller, geometric shape portal, split-reality dual timeline, or phonk blade), 48 named VFX/transitions (both non-diagonal organic & aggressive blade/glitch sets), 12 cropping styles & 9:16 safe zones, 2.5D multi-plane alive-motion depth, and parallel AI orchestration (image-generator + Gemini Web + ChatGPT Web + headless Chrome CDP + yt-dlp + rembg).
  Use whenever asked for a cinematic, dangerous, dark, phonk, editorial, thriller, promo, Instagram/WhatsApp Story, music-synced beat edit, or multi-layer photoreal VFX reel. (For calm YPP-compliant Hindi documentary Shorts/long-form, use hybrid-gpu-video-studio instead.)
---

# Dangerous VFX Editor v2.0 (Anti-Template Creative Director)

Production engineering playbook synthesized from **117 indexed VFX/editing videos** ([80_plus_video_catalog.md](./references/80_plus_video_catalog.md)), technical AE/Resolve breakdowns, and real production post-mortems ([ai_pipeline_and_lessons.md](./references/ai_pipeline_and_lessons.md)).

## Routing: When to Use This Skill
- **Use `dangerous-vfx-editor`:** Cinematic promo/Story reels (`9:16`), music beat-drop edits, editorial brand intros, analog thrillers, dark phonk / Brazilian funk / drill / synthwave / DnB edits, multi-layer photoreal VFX montages.
- **Use a documentary/explainer workflow instead:** Calm YPP-safe Hindi/English documentary Shorts (`45–55s`), `16:9` long-form documentaries (`6–12 min`), or news/history explainers with voiceover captions.

## LAW #0 — ANTI-TEMPLATE CREATIVE DNA (MANDATORY BEFORE ANY EDIT!)
> **NEVER make two videos look or sound like the same template!** Every project **MUST** create `<project-name>/src/CREATIVE_DNA.json` ([creative_variety_engine.md](./references/creative_variety_engine.md)) **before** downloading audio or writing render code, choosing a **fresh, non-repeating** combination across **7 independent axes**:
1. **Fresh Audio World & Track** — Pick from **8 genres** (Drift Phonk, Brazilian Funk/Montagem, Dark Trap/UK Drill, Cyberpunk Industrial, Orchestral Hybrid Trailer, Moody Night-Drive R&B/Synth, Classic Disco/Rock Flip, High-Speed DnB). **NEVER hardcode or repeat the previous video's song!** Search a brand-new `(No Copyright)` / topic-matched track via `yt-dlp`.
2. **Fresh Color Grading World** — Pick from **8 palettes** (`noir_blood`, `cyber_acid`, `arctic_steel`, `tokyo_neon`, `desert_amber`, `emerald_velvet`, `silver_gelatin`, or `obsidian_gold` max 1 in 8!).
3. **Fresh Editing Archetype** — Pick 1 of **6 structurally different timelines** (*A: Continuous One-Take Morph*, *B: Kinetic Editorial Magazine + Behind-Subject Depth Type*, *C: Analog Found-Footage Thriller*, *D: Geometric Portal & Shape Engine*, *E: Split-Reality Dual Timeline*, *F: Aggressive Phonk Blade & Shatter — ONLY when user asks for blade/phonk/haunted!*).
4. **3–4 Primary Transitions Max** — Match the archetype (**do NOT dump diagonal slash + X-shatter + matrix into every video!**). Rotate in organic/non-diagonal tools: `iris_portal_wipe`, `film_burn_transition`, `liquid_warp`, `split_door_wipe`, `step_print_echo`, `behind_subject_text`, `paper-rip tear`.
5. **Alive-Motion Rule (Kill the "Static Photo in Template" Look)** — Prefer real video/motion clips first. Whenever using stills, EVERY shot MUST run **2.5D multi-plane depth separation** (`bg` blur/slower/opposite pan + `mid` fog/particles/giant text + `fg` cutout/faster + `optic` flare/inertia). Never drop flat photos inside repeated borders!
6. **Typography Personality** — Pick 1 of 6 (`brutalist_wide`, `editorial_serif`, `mono_terminal`, `hollow_outline`, `behind_subject`, `pure_cinema`).
7. **100% Topic-Specific B-Roll** — Generate/source fresh metaphors native to THIS subject only (tech/UI = real scrolling screens & workspace; sports = sweat/chalk/rim-light; travel = golden-hour skies & analog burns). **Never recycle unrelated storm horses, dragons, or floating sky eyes across projects!**

## Hardware & Output Defaults (Cross-Platform)
- **Specs:** Mid-range laptop baseline (`6C/12T` CPU, `8 GB` RAM), Python `3.12` (`cv2`, `numpy`, `scipy`, `PIL`, `rembg`, `websockets`), FFmpeg `9.0.1`, Chrome/Edge.
- **Project Location:** Always store user projects in `<WORKSPACE>/<project-name>\` (`src\`, `assets\`, `cutouts\`, `bgs\`, `qa\`).
- **Never Permanently Delete:** Move discarded files to OS Recycle Bin / Trash (`SendToRecycleBin`), never force-delete.
- **Encode Master (`9:16` vertical Story/Reel):** `1080×1920`, `30 fps` CFR (`-r 30 -video_track_timescale 15360`), `libx264 -preset veryfast -crf 17 -pix_fmt yuv420p`, `aac -b:a 192k 48000 Hz stereo -movflags +faststart`. Story sweet spot `24–34s`; music reels max `58s`.
- **Sequence Cache Safety:** Always key lazy image-sequence caches by **full absolute file path** (`seq_list[idx]`), never truncated prefixes.

## 12 Quality Laws (Learned From Real Failures)
1. **ZERO Cheap Templates:** No L-bracket HUD ticks, no white Polaroid cover-flow cards, no diamond masks, no hard gold eye-band boxes ("range bars"), no recycled transition packs.
2. **100% Locked Real Face & Zero Synthetic Expressions:** Keep real faces constant; never warp expressions, paste mismatched heads, or switch to sketch/cartoon unless asked.
3. **ZERO Chopped or Floating Limbs:** Visually audit `CUTOUTS_QA.jpg` on dark BG. Retire any cutout with clipped hands/legs or translucent face alpha — use the **full photo** instead.
4. **Never Stack Two Faces Center-On-Center:** Never place a foreground cutout over a background photo containing a face. Pair cutouts strictly with **faceless** depth-blurred plates.
5. **1:1 Aspect Ratio Always:** Never stretch crops non-uniformly (`fit_cover` only). Align sky double-exposures at exact `1:1` native scale on iris coordinates.
6. **Real Painted/Photo/Video Backgrounds Only:** Never fake ocean lines, bokeh blocks, sunbursts, noise fire, or HTML-looking boxes behind real subjects.
7. **Eliminate Corner Watermarks & Bad AI Text:** Always crop `trim_br=0.15` on Gemini Web images. Skip AI video clips with garbled typography.
8. **Respect Story Meaning & Tone:** Never use funeral/pyre/death motifs for living subjects; match palette & typography strictly to topic mood.
9. **Verify Font Glyphs Before Rendering:** Avoid blind `₹` / `→` / emoji glyphs in `Impact`/`Orbitron` (`RS.1K+`, `TO`); inspect every rendered line in `--preview`.
10. **Unique, Unmuted, Mastered Audio:** Pick a **new track** per project (`subbass/rms` matched to genre; no-copyright for commercial Stories), master `-13.5 LUFS`, `TP -1.0 dBTP`, build per-frame `bass_30` array.
11. **Zero Subtitles Unless Requested:** Use sparse kinetic/behind-subject titles only on commercial/editorial promos; `pure_cinema` = zero text on music reels.
12. **Mandatory Pre-QA + Boundary Check + Post-MP4 Visual QA:** Run `--preview` (`22–24` tiles) -> inspect via `read_file`; run `--check` across every exact cut boundary frame (`u=0.0`); verify final MP4 via `ffprobe -count_frames` + extract **24-frame sheet straight from the final MP4** and inspect via `read_file`.

## 48 Named Effects, VFX & Transitions (Quick Index)
Full AE / CapCut / Resolve / Premiere / Python step-by-step recipes: **[effects_transitions_encyclopedia.md](./references/effects_transitions_encyclopedia.md)**

- **Slash / Wipe / Shatter (1–7):** `Diagonal Blade Slash Wipe`, `4-Quadrant X-Shatter Split`, `Diagonal Laser Crack Charge`, `Dual Diagonal Split Showcase`, `Match-Cut Whip Pan`, `Luma / Sky Double-Exposure Wipe`, `Hard Beat / Strobe Cut`
- **Velocity / Time / Camera (8–14):** `Velocity Speed Ramp`, `Bass-Driven Zoom Pump`, `Damped Recoil Shake`, `4-Tap Radial Zoom Blur`, `Directional Angle Motion Blur`, `Dutch-Angle Snap Roll`, `Frame-Sequence Turnaround Scrub`
- **Haunted / Horror / Flash (15–18):** `1-Frame Haunted Invert Flash`, `Targeted Haunted Eye Flash`, `Warm/Cool Silver-Mono Impact Flash`, `Glitch Flicker & Posterize Stutter`
- **Datamosh / Glitch / CRT (19–22):** `Pixel-Melt Datamosh`, `Diagonal RGB Split`, `Horizontal CRT Slice Roll`, `CRT Scanline Overlay`
- **Cutout / Depth / Matrices (23–28):** `Shallow-DOF Parallax Cutout Anchor`, `3-Lane Diagonal Face Matrix (+28°)`, `4-Lane Hyper-Shutter Matrix (-28°)`, `4-Way Mirror Kaleidoscope`, `Floating 3D-Perspective UI/Photo Slab`, `Dual Vertical Filmstrip Frame`
- **Color / Light / Typography / Audio (29–38):** `Obsidian/Teal/Gold Grade`, `Analog Highlight Halation`, `Anamorphic Lens Flare`, `Depth Bokeh Snow/Embers`, `Half-Res 35mm Film Grain + Vignette`, `Glowing Brand Logo Reveal`, `Kinetic Orbitron/Syne Typography + Scrim`, `Pre-Lap Audio Riser + Vacuum Drop`, `Shadow-Preserving Screen Double Exposure`, `Slow Push/Pull Ending Fade`
- **Non-Diagonal / Organic / Alive-Motion (39–48 — USE TO BREAK TEMPLATES!):** `Iris / Circular Portal Wipe`, `Text-Knockout Zoom-Through`, `Behind-Subject Depth Typography`, `Wong Kar-wai Step-Print Ghost Trail`, `Organic Film Burn / Light-Leak Transition`, `Liquid Displacement / Heat-Haze Warp`, `Split-Door Sliding Gate`, `Match-Cut Silhouette Morph`, `Paper-Rip / Grunge Tear Wipe`, `2.5D Multi-Plane Depth Dolly`

## 12 Cropping, Framing & Masking Styles (Quick Index)
Full pixel maps, `16:9 → 9:16` rules, `rembg u2netp` protocol & rim-light tables: **[cropping_framing_masking_guide.md](./references/cropping_framing_masking_guide.md)**
1. `Center-Axis Vertical Portrait` · 2. `Aspect-Preserving Cover Crop (fit_cover)` · 3. `Extreme Macro Eye Crop` · 4. `1:1 Sky Double-Exposure Band` · 5. `Full-Body Flush-Bottom Anchor` · 6. `Full-Scene Limb-Safe Preserve` · 7. `Rule-of-Thirds Upper Power-Line` · 8. `Over-the-Shoulder / Back-View Horizon` · 9. `Triptych 1:1 Vertical Slice` · 10. `Diagonal Ribbon Slice (±28°)` · 11. `3D-Perspective Floating Slab` · 12. `Corner-Watermark Trim (trim_br=0.15)`

## Multi-Tool AI Orchestration Quick Guide
Full prompts, login/cap checks & fallback trees: **[ai_pipeline_and_lessons.md](./references/ai_pipeline_and_lessons.md)**
- **Built-in `image-generator`:** Face-locked hero stills (retry `503` once; stop on `429`).
- **Gemini Web (`browser` subagent, `Model: "flash"`):** Faceless 2K B-roll text-to-image ONLY (`setInputFiles` blocked on auth hosts); download via `lh3.googleusercontent.com/...=d?authuser=<N>`; apply `trim_br=0.15`; skip garbled AI video text.
- **ChatGPT Web (`browser` subagent, `Model: "flash"`):** Parallel faceless B-roll fallback; check login & daily Free cap first.
- **Headless Chrome CDP (`websockets`):** Real `1080×1920` mobile (`540×960 @ DPR 2`) & `1440×900` desktop UI screenshots.
- **`yt-dlp`:** Fresh track discovery per `CREATIVE_DNA.json` (`visionos` fallback when `403` hits).
- **`rembg` (`u2netp`):** Fast `4.36 MB` foreground cutouts — visually audit every single cutout before use.

## Deep References
- [creative_variety_engine.md](./references/creative_variety_engine.md) — **Mandatory `CREATIVE_DNA.json`**, 8 audio worlds, 8 color worlds, 6 archetypes, 6 typography modes, alive-motion rules & topic-specific metaphor map.
- [effects_transitions_encyclopedia.md](./references/effects_transitions_encyclopedia.md) — **48 named VFX & transitions** with NLE/AE/CapCut/Resolve/Python steps, frame timing, combos & mistakes.
- [cropping_framing_masking_guide.md](./references/cropping_framing_masking_guide.md) — **12 cropping styles**, `9:16` safe-zone pixel map, cutout QA & rim-light tables.
- [vfx_numpy_cookbook.md](./references/vfx_numpy_cookbook.md) — Verified Python/OpenCV/NumPy/FFmpeg engine code (diagonal + organic non-diagonal + 8-palette grader + 2.5D depth dolly).
- [ai_pipeline_and_lessons.md](./references/ai_pipeline_and_lessons.md) — Exact ChatGPT/Gemini/`image-generator`/CDP/`yt-dlp` workflows + production post-mortem.
- [80_plus_video_catalog.md](./references/80_plus_video_catalog.md) — **117 real YouTube VFX/editing videos** indexed across 10 disciplines.
