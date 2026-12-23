# Complete Effects, VFX & Transitions Encyclopedia (38 Named Techniques)

Exhaustive step-by-step field manual. Every entry lists: **Exact Names**, **When to Use**, **Frame Timing (`30 fps` / `60 fps`)**, **How to Apply (After Effects / CapCut / Resolve / Premiere)**, **Exact Python/OpenCV Params**, **Best Stack Combo**, and **What Breaks It**.

---

## A. Slash, Wipe & Shatter Transitions

### 1. Diagonal Blade Slash Wipe (`Time Slice` / `Katana Cut` / `Diagonal Linear Wipe`)
- **When / Where:** Rapid beat-synced cuts (`Acts 0, 2, 3, 5`), switching between outfits, stallion ↔ balcony, website hero ↔ dragon fire. Alternate `+34°` / `-34°` every cut.
- **Timing:** `4–7` frames @ `30 fps` (`0.14–0.22s`); `8–14` frames @ `60 fps`.
- **How to Apply (NLE / AE):**
  - *AE:* New solid matte → Pen diagonal corner-to-corner (or `Linear Wipe`, angle `34°` / `135°`, feather `0–4px`). Keyframe `0% → 100%` over `5` frames. Easy Ease (`F9`) → Graph Editor pull left handle tight for exponential snap. Add glowing beam stroke (`Deep Glow` cyan/gold, width `6–14px`) + `Directional Blur` aligned to `34°` (`length 200 → 0`).
  - *CapCut:* Split on kick → apply diagonal wipe / `Flash Slash` mask + `Chromatic` flash + short whoosh pre-lapped `3` frames.
- **Python Params:** `diagonal_slash_wipe(A, B, u, positive=True, glow_col=CYAN, edge_w=0.014, angle_blur=True)`.
- **Best Combo:** Blade slash + aligned `directional_angle_blur(k=19, angle=±34°)` + `diagonal_rgb_glitch(px=10)` on final frame + sharp metallic whoosh.
- **Mistake:** Slow linear ease (looks PowerPoint-y) or `edge_w > 0.05` (looks foggy, not razor sharp).

### 2. 4-Quadrant X-Shatter Split (`Cross Scissor Shatter` / `4-Way Split Blast`)
- **When / Where:** **ONLY on nuclear bass drops** (`Drop #1`, `Monster Hit`, `Drop #2` finale). Max `2–3` times per 30s reel so it keeps shock value.
- **Timing:** `7–9` frames @ `30 fps` (`0.22–0.28s`).
- **How to Apply (AE):** Duplicate outgoing Clip A `4×`. Mask each into one diagonal quadrant using crossing `±34°` lines centered at `(W/2, H/2)`. On exact drop frame: push Right `+340px`, Left `-340px`, Bottom `+340px`, Top `-340px` with `ease_exp_snap` (`1-(1-u)^4`) while fading opacity `100% → 0%`. Add crossing `X` glowing blades (`width 8px`, feather `20px`) + `Radial Blur (Zoom, 40 → 0)`.
- **Python Params:** `x_shatter_split(A, B, u, glow_col=GOLD_LT)`.
- **Best Combo:** Pre-lap laser crack (`15–20` frames) → exact drop frame **1f `haunted_invert_flash`** → X-shatter → `bass^1.8` recoil shake + mono `<100 Hz` sub-drop.
- **Mistake:** Using on every normal cut (ruins climax impact).

### 3. Diagonal Laser Crack Charge (`Fracture Pre-Drop` / `Energy Split Buildup`)
- **When / Where:** Inside **Bass Vacuums** (`0.8–1.2s` *right before* a drop) cutting diagonally across eyes or sunglasses.
- **Timing:** `18–36` frames @ `30 fps` (`0.6–1.2s`).
- **How to Apply (AE):** Draw diagonal vector line through subject eyes/glasses. Animate `Trim Paths End 0% → 100%`, expand `Stroke Width` exponentially (`2px → 18px`), add `Deep Glow` (`gold → crimson` as `u > 0.72`). Stack increasing `RGB Split (0 → 12px)` and `CRT Scanlines`.
- **Python Params:** `diagonal_crack_laser(fr, u, positive=True, col=CRIMSON)` — add twin `positive=False` when `u > 0.45` for X-charge.
- **Best Combo:** Audio high-pass/vacuum silence + slow-mo `0.22×` velocity crawl + heartbeat shake.
- **Mistake:** Leaving thick line static instead of growing length + width exponentially.

### 4. Dual Diagonal Split Showcase (`Half-Screen Slash Compare`)
- **When / Where:** Comparing 2 complementary faceless/scenic assets (e.g., `PORTFOLIO_HERO` mountain + `APP_CARD` — or two *distinct* camera angles).
- **Timing:** `0.8–1.2s` hold with gentle breathing wave (`0.48 + 0.10*sin`).
- **How to Apply:** Diagonal mask split `±34°` with `2px` white core + cyan/gold glow edge (`edge_w=0.012`).
- **Mistake:** **NEVER bisect two different human body poses down one torso** (creates grotesque mismatched hands/shoulders, e.g. `R10|R12`).

### 5. Match-Cut Whip Pan (`Horizontal / Vertical Motion Whip`)
- **When / Where:** Connecting fast real-world scenes (`B06` wet street → `R03` rain car; `B07` hall → `R04` staircase).
- **Timing:** `3–4` frames exit blur + `3–4` frames entry blur (`0.12s` each side).
- **How to Apply (AE/Premiere):** Animate `Offset` / `Position X` (`±600px`) with speed-graph spike at the cut. Apply `GaussianBlur` strictly horizontal `(37, 3)` (or `Directional Blur 90°`) decaying `37 → 3`.
- **Python Params:** `motion_blur_h(fr, k=37 - int(dt * 260))` + sweeping `add_anamorphic_flare`.
- **Mistake:** Using vertical blur on a horizontal pan, or forgetting audio whoosh peak on the cut frame.

### 6. Luma / Sky Double-Exposure Wipe
- **When / Where:** Hero atmospheric openings and emotional finales (`R07` balcony sky filled with `B04` fireworks or `R08` burning eyes).
- **Timing:** `1.8–3.0s` slow breathing hold.
- **How to Apply:** Soft gradient mask isolating sky (`y < 680`, feather `45px`, `GaussianBlur sigma=14`). Blend upper plate via `Screen` (`opacity 0.72–0.88`). Keep lower body/hands/railing **100% untouched**.
- **Python Params:** `r07_sky_mask = cv2.GaussianBlur(np.clip((680 - yy)/210, 0, 1)**1.3, (45, 45), 14.0)`.
- **Mistake:** Bleeding sky overlay across hair, shoulders, or palace domes.

### 7. Hard Beat Cut + Flash Reset (`Strobe Cut`)
- **When / Where:** Rapid half-beat montage blitz (`0.235s` = `7` frames @ `30 fps` / `14` frames @ `60 fps`).
- **Timing:** Exact kick timestamp, zero cross-dissolve.
- **Best Combo:** Alternating `zoom_pan` micro-pan direction (`+dx` / `-dx`) + every 3rd slot hits 2-frame `mono_chrome_hit`.

---

## B. Velocity, Time & Camera Motion VFX

### 8. Velocity Speed Ramp (`Slow-Mo Breathe → Explosive Snap`)
- **When / Where:** Foundation of EVERY dangerous/phonk edit — applies to zoom, position, and source frame scrubbing (`hero_frames`, `dragon_frames`, `horizontal_frames`).
- **Curve Formula:**
  - `u < 0.68`: slow creep (`0.22 × (u / 0.68)`) — builds dread/tension.
  - `u >= 0.68`: violent acceleration (`0.22 + 0.78 × ((u - 0.68)/0.32)^2.9`) — slams into next cut!
- **How to Apply (AE / Twixtor):** Enable Time Remapping (`Ctrl+Alt+T`), place keyframes at beat start/end, Graph Editor → Speed Graph → valley at `25%` speed, mountain spike `300–500%` entering the cut. Enable Pixel Motion / Optical Flow (`Twixtor`) on low-fps clips.
- **Python Params:** `velocity_ramp(u)` and `ease_exp_snap(u)`.
- **Mistake:** Linear zoom (`1.0 → 1.2` constant speed) — instantly looks robotic/template-y.

### 9. Bass-Driven Zoom Pump (`Kick Punch`)
- **When / Where:** Continuous background/cutout breathing synced directly to real 808 energy.
- **How to Apply:** Add `scale += bass_30[f] * 0.05..0.09` (background) or `* 0.04..0.06` (foreground cutout slightly less for parallax depth!).
- **Mistake:** Over-pumping (`> 0.18`) — causes seasick wobble and clips subject head!

### 10. Damped High-Frequency Recoil Shake (`Bass Wiggle`)
- **When / Where:** Strictly on kick hits & heavy drops (zero jitter during quiet suspense unless subtle tremble).
- **How to Apply (AE):** `wiggle(50, 22)` multiplied by audio-amplitude slider squared (or exponential decay `exp(-dt * 12)`).
- **Python Params:** `shake_xy(t, bass, amp=18..22)` where `mag = amp * (bass ** 1.75)`.
- **Mistake:** Constant un-damped shake (looks like broken phone footage).

### 11. 4-Tap Radial Zoom Blur (`After Effects Optics Blur` / `S-Tier Lead-Out`)
- **When / Where:** Last `15–20%` of a shot pulling into a hard cut, or first `0.2s` of opening hook, or first `0.45s` of an X-shatter blast.
- **How to Apply (AE):** `CC Radial Fast Blur` (`Amount 0 → 35`, Center locked at subject eyes `y ≈ 0.42–0.44 * H`, Zoom = `Brightest` or `Standard`).
- **Python Params:** `radial_zoom_blur(rgb, strength=0.07..0.14, taps=4)` (crop bias `0.42–0.44` anchors eyes!).
- **Mistake:** Centering blur at `y=0.5` when subject eyes sit at `y=0.35` (smears face sideways!).

### 12. Directional Angle Motion Blur (`Slash-Aligned Streak`)
- **When / Where:** Frames `2–6` inside a diagonal slash wipe (`+34°` / `-34°`).
- **Python Params:** `directional_angle_blur(rgb, k=19, angle_deg=±34.0)` — `k` must be odd `>= 3`.
- **Note:** On laptop CPUs, cap `k <= 21` for speed (`filter2D` scales `O(k²)`).

### 13. Dutch-Angle Snap Roll (`Tilt Recover`)
- **When / Where:** Entering full-bleed gallery shots (`Act 4`).
- **How to Apply:** Start rotated `rot0 = ±1.6°..1.8°`, snap back to `0°` via `ease_out(min(1, u * 2.4))` with `BORDER_REFLECT_101`.
- **Mistake:** Rotating `> 4°` with `BORDER_CONSTANT` (exposes black triangle corners!).

### 14. Frame-Sequence Turnaround Scrub (`3D Head Turn / Monster Roar`)
- **When / Where:** High-fps image sequences (`hero_frames`, `dragon_frames`, `horizontal_frames`, `faq_frames`).
- **How to Apply:** Index frames via `velocity_ramp(u) * (N-1)` so the head-turn / dragon-blast accelerates right into the beat drop! Always key cache by **full absolute path `seq_list[idx]`**.

---

## C. Haunted, Horror, Dark & Impact Flash VFX

### 15. 1-Frame Haunted Invert Flash (`Negative Stutter` / `Horror Flash`)
- **When / Where:** Exact drop frames (`Drop #1`, `Monster Hit`, `Drop #2`) and occasional teaser kicks (`duration <= 0.036–0.06s`, i.e. **`1–2` frames max!**).
- **How to Apply (AE):** Adjustment layer → `Invert` + `Curves` (boost contrast) + `Tint` (crimson `#FF263E`, champagne gold `#FCE292`, or electric cyan `#00D4FF`). Length: `1–2` frames.
- **Python Params:** `haunted_invert_flash(fr, strength=0.72..0.90, tint=GOLD_LT)`.
- **Mistake:** Holding invert for `> 4` frames (causes eye strain and looks broken).

### 16. Targeted Haunted Eye Flash (`Demon / Glowing Pupil Spike`)
- **When / Where:** Full-frame macro close-up portraits (`R08`) during bass vacuums and Drop #1 opening.
- **How to Apply (AE):** Track pupils (`Mocha AE` or circular masks `feather 30px`). Duplicate layer, crush exposure, boost core luminance, add crimson/gold `Deep Glow`, pulse opacity with `bass` or rising `u^1.4`.
- **Python Params:** `haunted_eye_flash(fr, iris_y=765, lx=295, rx=785, col=CRIMSON, strength=0.45..0.85)`.
- **Strength Rule:**
  - Subtle menace glint (opening `R08` macro): `0.18 + 0.24*bass` (`GOLD_LT`).
  - Full demon flare (pre-drop vacuum / Drop #1): `0.45–0.88` (`CRIMSON`).
  - **Distant sky double-exposure eyes (`R07`):** `strength = 0.0` (`glow_col=None` — natural poster blend, otherwise looks bug-eyed!).

### 17. Warm / Cool Silver-Mono Impact Flash (`Cinema B&W Hit`)
- **When / Where:** Hero cut landings (`2` frames max: `0.04–0.067s`) inside Acts 2, 3, 5, 6. Classier than pure white flash.
- **How to Apply:** Desaturate to luminance, apply S-contrast `((g - 110) * 1.38 + 128)`, **CRITICAL shadow floor `clip(..., 8..10, 255)`** so black tuxedos and velvet curtains keep fold texture! Tint warm `(1.07, 0.96, 0.80)` or cool `(0.90, 1.00, 1.12)`.
- **Python Params:** `mono_chrome_hit(fr, gain=1.13..1.18, warm=True/False)`.
- **Mistake:** Lower clip `0` (turns dark suits into flat black silhouettes).

### 18. Glitch Flicker & Posterize Stutter (`Unstable Horror Cadence`)
- **When / Where:** Bass vacuums or intense close-ups (`Act 1`, `Act 5`).
- **How to Apply (AE):** `Posterize Time (12 fps)` + subtle brightness sine flicker (`0.95 + 0.05*sin(t*12)`) + `SCANLINES` (`8–9%` darkening every 4th row).

---

## D. Datamosh, Glitch, RGB & CRT VFX

### 19. Pixel-Melt Datamosh (`Simulated I-Frame Strip Smear`)
- **When / Where:** Hero-to-hero cuts (`1–2` times per act for variety against blade slashes — e.g. `C05`, `C11`, `R04→R12`, `R09` climax).
- **Timing:** `4–6` frames (`0.14–0.19s`).
- **How to Apply:**
  - *True:* `Avidemux` / `Datamosh 2` plugin removing I-frames between clips.
  - *Zero-Plugin Deterministic (Python):* Slice frame into `32px` horizontal strips; randomize per-strip progress lag `uniform(0, 0.45)`, roll rows `±110px * sin(prog * π)`, swap `A → B` strip-by-strip at `prog > 0.52`, mix `0.20 * p` smear + finish with `diagonal_rgb_glitch`.
- **Python Params:** `pixel_melt_datamosh(A, B, u, seed=f)`.

### 20. Diagonal RGB Split / Chromatic Aberration
- **When / Where:** First `2–3` frames after any kick (`dt < 0.065s`, `bass > 0.62`), peak glitch hits, and laser crack charge.
- **How to Apply (AE):** Split RGB (`Shift Channels` / `CC Channel Offset`), offset Red `(+px, -px/2)` and Blue `(-px, +px/2)` diagonally (way more aggressive than horizontal-only!).
- **Python Params:** `diagonal_rgb_glitch(fr, px=9..14, slices=2..4, seed=f)`.
- **Mistake:** Leaving RGB split permanently active (tires viewer's eyes & cheapens sharp portraits).

### 21. Horizontal CRT Slice Roll (`Analog Tear`)
- **When / Where:** Stacked inside `diagonal_rgb_glitch` (`slices=2..4` random bands `18–95px` tall shifted `±62px`).

### 22. CRT Scanline Overlay
- **When / Where:** Tension vacuums (`Act 1`, `Act 5`) only — lifts off cleanly on drops for instant visual clarity relief!
- **Python Params:** `SCANLINES = (1.0 - 0.08 * ((yy.astype(np.int32) % 4) == 0))[:, :, None]`.

---

## E. Cutout, Depth, Parallax & Multi-Layer Matrices

### 23. Shallow-DOF Parallax Cutout Anchor (`Real Lens Separation`)
- **When / Where:** Hero portraits standing over scenic B-roll (`Act 2`).
- **How to Apply:**
  - Background: `GaussianBlur(bg, (23, 23), 7.5)` darkened to `0.78–0.82` exposure (fakes `50mm f/1.4` bokeh!).
  - Foreground cutout: Slide horizontally opposite background pan (`side * (1 - eu) * 160` px), ground flush at `bottom_y = H`, drop shadow (`offset +14x, +16y`, `GaussianBlur 25px`, `0.56` opacity), and **environment-matched rim light**!
- **Exact Rim Light Strength Rule:**
  - Bright indoor marble/gilded hall (`C11` in `B07` Versailles): **`0.22–0.28`** (subtle natural wrap!).
  - Cold snow palace (`C01` in `B02`): **`0.32–0.38`** (`(208, 228, 255)`).
  - Fire/dragon/crimson stage (`C10`, `C05`): **`0.48–0.62`** (`GOLD_LT` / `CYAN` / crimson).
- **Python Params:** `anchor_cut(bg, cut, cx, H, scale, rim_col, rim_strength, tint)`.

### 24. 3-Lane Counter-Scrolling Diagonal Face Matrix (`+28°`)
- **When / Where:** High-energy escalation (`Act 4`, `16.4–21.5s`).
- **How to Apply:** Divide screen along rotated coordinate `DIAG_30` into `3` equal angled ribbons (`span=1120px`). Even lanes slide `+dx/+dy`, odd lanes slide `-dx/-dy`. Switch decks on every `0.65–1.13s` bar. Separate lanes with glowing `7.5px` laser beams (`CYAN` or `GOLD_LT` pulsing with `0.95 + 0.65*bass`).
- **Python Params:** `diagonal_ribbon_matrix(imgs, t, bass, positive=True, lanes=3)`.

### 25. 4-Lane Hyper-Shutter Diagonal Matrix (`-28°`)
- **When / Where:** Peak bass drop escalation (`Act 5`, `21.5–25.5s`) — swap 4-image deck every `0.31–0.47s` kick, alternating `+28°` / `-28°`, layering `mono_chrome_hit` every 2nd slot.
- **Python Params:** `diagonal_ribbon_matrix(imgs, t * 1.45, bass, positive=(slot % 2 == 0), lanes=4)`.

### 26. 4-Way Mirror Kaleidoscope (`Pure Architecture Symmetry`)
- **When / Where:** Peak chorus/drop impact (`1–2s` max, replaces disliked diamond masks!).
- **How to Apply:** Resize frame to `(W/2, H/2)` → mirror horizontally `[q, flip(q,1)]` → mirror vertically `[top; flip(top,0)]`. Place **solid foreground cutout** (`C05` / `C02`) dead-center in front!
- **Python Params:** `kaleidoscope_4way(screen_blend(B04, drag, 0.52), zoom=1.05 + u*0.14 + bass*0.08)`.

### 27. Floating 3D-Perspective UI / Movie-Still Slab
- **When / Where:** Website/app promos (`desk_hero`, `mob_hero`, `mob_founder`, `mob_faq`, `mob_register`, `mob_pricing`, `APP_CARD`) AND luxury movie-still galleries (`R03+R10`, `R04+R12`) — replaces tacky white Polaroid cards!
- **How to Apply (AE 3D Layer / Python Homography):** `4px` metallic gold/cyan border (zero white border, zero fake caption strip), perspective skew `tilt_x = ±0.18..0.45`, soft cast shadow (`GaussianBlur 45px`, offset `+18x, +22y`, `0.65` opacity), flying over blurred glowing B-roll.
- **CRITICAL Safety Guard:** Return unchanged canvas if `scale < 0.02 or opacity <= 0.01`, clamp `nw, nh >= 4`.
- **Python Params:** `place_slab_3d(canvas, img, cx, cy, target_w, tilt_x, scale, opacity, border_col)`.

### 28. Dual Vertical Filmstrip Border Frame
- **When / Where:** Classic music-reel section (a classic music-reel edit kept tail at `39.2s`) — flanking side filmstrip rails scrolling vertically opposite directions behind solid center portrait (`C02`).

---

## F. Dark-Luxury Color, Light, Atmosphere & Typography VFX

### 29. Obsidian / Teal / Champagne-Gold Luxury Grade
- **Tone Curve Recipe:** Anchor bottom-left black point slightly lifted (`2–4%`) then crush lower shadows (`15 → 10`) for rich obsidian (not muddy gray); midtone S-curve (`75 → 80`, `30 → 25`).
- **Color Split:** Shadows cool petrol-teal (`190–210°`, Red `-10`, Blue `+22..24`); Highlights champagne gold (`35–45°`, never neon orange).
- **Python Params:** `grade_imperial(fr, contrast=1.18..1.30, crush=8..20, cool_shadow=True/False)`.

### 30. Analog Highlight Halation & Deep Glow
- **When / Where:** High-contrast edges (eyes, chandeliers, sparks, metallic jewelry, logo edges).
- **Recipe:** Threshold only top highlights → tight-feathered deep crimson/orange-red glow (`15–25%` opacity). For cyan/gold logos: `GaussianBlur(alpha, (41, 41), 15.0)` additive aura (`0.72–0.95 + 0.40*bass`).

### 31. Anamorphic Horizontal Lens Flare Sweep
- **When / Where:** Hero cut landings (`0.20s` decaying sweep left → right), banquet table candles, marble throne gold gleam, pre-splice climax bloom.
- **Python Params:** `add_anamorphic_flare(fr, pos_x, pos_y, strength=0.28..0.50, col=(255, 212, 138))`.

### 32. Depth Bokeh Snow / Rising Fire Embers
- **When / Where:** Unifying composited foreground cutouts with B-roll plates (depth parallax!).
- **Recipe:** `32–44` particles, random speeds `55–210 px/s`, sinusoidal drift `sin(t*1.6 + phase)*38`, radius `2.0–5.8px`, `cv2.addWeighted(..., 0.22–0.34)` — snow falls (`dir_y=+1.0`, cool `(228,238,255)`), fire embers rise (`dir_y=-1.0`, warm `(255,168,64)`).

### 33. Half-Res Tactile 35mm Film Grain + Radial Vignette
- **When / Where:** Final universal pass on EVERY frame (`0.35 * r^2` vignette clamped `0.28..1.0`; `4` cycling half-res normal noise plates `sigma=3.2..4.2` resized to `W×H`). Eliminates H.264 shadow banding!

### 34. Glowing Transparent Brand Logo Reveal
- **When / Where:** Commercial/Story hook (`1.4–2.5s`) and finale CTA (`26.1–28.9s`).
- **Recipe:** Blur (`21px`) + dim (`48%`) background UI/hero plate so ZERO text fights the logo; key off-white background to alpha `0`; brighten dark logo RGB (`×1.24 + 18`) so navy strokes shine on obsidian; add `41px` cyan/gold outer aura pulsing with `bass`.

### 35. Kinetic Anti-Aliased Orbitron / Syne Typography + Scrim
- **When / Where:** Promo/Story hooks, service callouts, price reveals, CTA stacks (NO subtitles on pure music reels!).
- **Recipe:** Pre-render RGBA sprites via PIL (`ImageDraw` + `ImageFilter.GaussianBlur(14)` colored glow pass + `(4,5)` black shadow + crisp solid top pass + rounded dark scrim `alpha 0.44–0.72`!). Animate entry with `ease_exp_snap` slide (`+60px → 0`).
- **Glyph Safety:** Replace `₹` with `RS.` (`RS.1K+ | RS.5K+ | RS.50K+`) and `→` with `TO` on `Impact`/`Orbitron` (verify every glyph inside `--preview`!).

### 36. Pre-Lap Audio Riser + Vacuum Drop Combo
- **Technique:** Hunt real silence-to-808 vacuums (`bass < 0.05 → > 0.65`) or add `3–5` frame pre-lapped high-pass risers peaking on the exact cut frame.

### 37. Shadow-Preserving Screen Double Exposure
- **Technique:** `s = 1 - (1 - b)*(1 - t)` — never blows out bright skies the way raw `add` does; ideal for fire/fireworks/eyes inside twilight skies.

### 38. Subtle Slow Push / Pull Ending Fade
- **Technique:** Final `1.0–1.3s`: gentle zoom `1.02 → 1.08` + smooth luminance fade `1.0 → 0.0` locked directly to FFmpeg `afade=t=out:d=1.3`.

---

## G. Non-Diagonal, Organic & "Alive-Motion" Techniques (Anti-Template Set)

### 39. Iris / Circular Portal Wipe (`Zoom-Through Lens` / `Aperture Reveal`)
- **When / Where:** One-take morphs, luxury architecture, travel, portal reveals (`Archetype A / D`) — zero harsh blade lines!
- **Timing:** `8–15` frames @ `30 fps` (`0.26–0.50s`).
- **How to Apply (AE / Resolve):** Animate circular Mask Expansion (`0 → 2200px`, `Feather 40–120px`) centered on a focal point (eye, car headlight, phone lens, logo core). Simultaneously zoom outgoing Shot A around that exact point (`1.0 → 1.65`) so the camera flies *into* the portal!
- **Python Params:** `iris_portal_wipe(A, B, u, cx=W*0.5, cy=H*0.42, feather=85.0)`.
- **Best Combo:** Low-pass air whoosh + radial zoom blur + subtle cyan/amber rim halo on expanding circle edge.

### 40. Text-Knockout Zoom-Through (`Typography Window Reveal`)
- **When / Where:** Opening hooks for brands, cities, apps, chapters (`Archetype B / D`).
- **How to Apply (AE):** Place giant bold word (`SCALE 100%`) as Track Matte (`Alpha Matte`) over incoming Shot B. Zoom text exponentially (`100% → 2800%`) so the camera literally flies straight *through* the letter `"O"` or `"A"` into full-screen Shot B!
- **Python Params:** Pre-render crisp white mask of oversized bold letter centered on a solid stroke stem → `scale = 1.0 + (u ** 3.2) * 18.0`.

### 41. Behind-Subject Depth Typography (`3-Layer Magazine Sandwich`)
- **When / Where:** Creator intros, fashion edits, Nike/Apple-style promos (`Archetype B`) — instantly breaks the "flat photo + caption on top" template look!
- **Layer Order (Bottom → Top):** `1. Graded BG plate` → `2. Giant display word (slide X or scale breathe)` → `3. Atmospheric fog/light-leak (opacity 0.18)` → `4. Foreground subject cutout (anchor_cut)`.
- **Python Params:** `behind_subject_text(bg, cut, rgba_text, dx_text, scale_cut, rim_col, rim_strength)`.
- **Mistake:** Covering `> 70%` of the word behind a wide torso so it becomes illegible — position headline across `y = 26–44%` (around upper shoulders/hairline).

### 42. Wong Kar-wai Step-Print Ghost Trail (`Echo Shutter` / `Dream Smear`)
- **When / Where:** Moody night drives, analog thrillers, emotional music bridges (`Archetype C`) — creates fluid *cinema motion* instead of crisp frozen stills!
- **How to Apply (AE):** `Posterize Time (8–12 fps)` + `Echo` (`Number of Echoes: 4–6`, `Decay: 0.62`, `Operator: Screen` or `Composite in Back`, time offset `-0.04s`).
- **Python Params:** `step_print_echo(frames_buf, decay=0.60)` keeping a rolling 4-frame history buffer!
- **Best Combo:** `desert_amber` or `tokyo_neon` palette + subtle film grain + reverb tail swell.

### 43. Organic Film Burn / Light-Leak Transition (`35mm Flash Melt`)
- **When / Where:** Lifestyle, travel, documentary thrillers, retro/disco edits (`Archetype C`). Replaces digital glitch flashes with *warm analog cinema*!
- **How to Apply (AE / Resolve):** Screen-blend a sweeping amber/crimson radial leak off-frame left/right (`peak opacity 0.85–1.0` at `u = 0.50`) while hard-cutting `A → B` right under the brightest bloom frame!
- **Python Params:** `film_burn_transition(A, B, u, col=(255, 118, 28))`.

### 44. Liquid Displacement / Heat-Haze Warp (`Ripple Morph`)
- **When / Where:** Dream sequences, desert/fire heat, underwater transitions, acid-chrome bass wobbles (`Archetype C / D`).
- **How to Apply (AE):** `Turbulent Displace` (`Amount 0 → 85 → 0`, `Size 60–110`) synced strictly to `u = sin(π * progress)` across `8–12` frames.
- **Python Params:** `liquid_warp(fr, amp=18.0, freq=0.025, phase=t*8.0)` using `cv2.remap` sinusoidal coordinate displacement!
- **Mistake:** High frequency (`> 0.08`) looks like broken static instead of lush liquid optics.

### 45. Split-Door Sliding Gate (`Center Shutter Open / Close`)
- **When / Where:** Reveal moments in architectural, editorial, luxury SaaS, and trailer edits (`Archetype B / E`).
- **How to Apply:** Cut Shot A down the vertical center (`x = W/2`, OR horizontal `y = H/2`). Slide Left half `-W/2` and Right half `+W/2` with `ease_exp_snap`, revealing Shot B zooming softly forward (`1.12 → 1.0`) behind a thin `2px` specular center line!
- **Python Params:** `split_door_wipe(A, B, u, vertical=True, edge_col=(255, 255, 255))`.

### 46. Match-Cut Silhouette Morph (`High-Contrast Shape Bridge`)
- **When / Where:** Classy prestige edits connecting two unrelated subjects sharing a similar shape (e.g., round headlight → moon; head silhouette → mountain peak).
- **How to Apply:** Push Shot A contrast into clean dark silhouette over bright sky (`0.25s`), align center mass `(cx, cy)` identically with Shot B's shape, cross-fade `4` frames directly under a directional motion pulse.

### 47. Paper-Rip / Grunge Tear Matte (`Mixed-Media Collage Wipe`)
- **When / Where:** Streetwear, Brazilian Funk / hype promos, agency case studies (`Archetype B / E`).
- **How to Apply:** Build a jagged Perlin/sinusoidal noise edge mask (`edge_jitter = 32px`), offset a `10px` bright paper-fiber white strip along the tear seam, and animate vertically/horizontally over `5–8` frames (`stepped 12 fps` tactile feel!).

### 48. 2.5D Multi-Plane Depth Dolly (`Alive Still-to-Cinema Rig`)
- **When / Where:** **Mandatory baseline whenever using still photographs!** Turns flat photos into moving 3D cinema shots!
- **How to Apply (AE 3D Camera / Python):** Separate `BG (Z=800, blur 14–22px, scale 1.0→1.18, pan -1.4×)` → `Mid particles/fog/text (Z=400, drift +0.4×)` → `Hero cutout (Z=150, scale 1.0→1.06, pan +0.8×)` → `FG blurred light-leak/bokeh (Z=0, pan +2.2×)`.
- **Mistake:** Moving BG and FG at the same speed/direction (flattens back into a dead slideshow!).
