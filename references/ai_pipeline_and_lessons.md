# AI Orchestration Pipeline & Production Post-Mortem

Exact workflows and hard-won engineering lessons verified across **3 full video productions** (a narrative 16:9 montage, a photoreal 9:16 music reel, and a dark-luxury brand Story) in this Antigravity workspace.

## 1. Multi-AI Asset Generation Playbook (Parallel, Zero Waste)

| Tool | Best For | Known Limits / Blocks | Exact Verified Workaround |
|---|---|---|---|
| **Built-in `image-generator` (`gemini-nano-banana-3`)** | **Face-locked hero stills** (pass real user reference photo + photoreal ARRI/DSLR prompt; run parallel subagents for batch stills) | Transient `HTTP 503`; daily quota `HTTP 429` (~`4h51m` cooldown) | Retry `503` once; when `429` hits, immediately switch faceless B-roll to Gemini/ChatGPT Web and reuse existing verified face plates. |
| **Gemini Web (`browser` subagent)** | **Faceless 2K cinema B-roll & painted backgrounds** (`9:16` or `16:9`) | `setInputFiles` **BLOCKED** on protected auth pages (`NAVIGATION_NEEDS_PERMISSION`); normal Download button may not persist to `downloads/` | Use Gemini Web **strictly text-to-image for faceless plates** (never try uploading user faces!). Download full-res directly via `https://lh3.googleusercontent.com/...=d?authuser=<N>` or `=s0-d?authuser=<N>`. **Always crop bottom-right `15%` (`trim_br=0.15`)** to kill the corner sparkle watermark! |
| **ChatGPT Web (`browser` subagent)** | **Parallel faceless B-roll** / backup when Gemini or built-in hits quota | Free tier hits daily image cap; sessions expire (`Log in` / `Sign up`) | Check login state first before dispatching; run ChatGPT + Gemini browser subagents **in parallel** only for independent faceless plates. Keep idle browser subagents alive instead of killing them. |
| **Headless Chrome CDP (`websockets`)** | **Real live-UI website screenshots** for SaaS/portfolio promo reels | Local HTML `file://` may block relative fetches or stick on preloaders | Serve folder via Python `http.server` on port `0`, launch `chrome.exe --headless=new --remote-debugging-port=...`, dismiss `#preloader`, capture **`540×960 @ DPR 2` (`1080×1920`)** mobile + **`1440×900`** desktop PNGs. Inspect sheet to skip sticky-scroll overlap frames! |
| **`yt-dlp`** | Song / copyright-free track download & video research | `HTTP 403` / `Only images` on some VEVO/mainstream clients | Default `visionos` client fallback works cleanly (`-f bestaudio`). For IG/FB/WhatsApp **business Stories**, always pick a **fresh `(No Copyright)` track** matching your `CREATIVE_DNA.json` audio world (drift phonk, Brazilian funk, UK drill, cyberpunk midtempo, orchestral trailer, synthwave, DnB — **NEVER repeat the same track across videos!**). |
| **`rembg` (ONNX)** | Solid foreground person cutouts | `u2net_human_seg.onnx` (`168 MB`) hit `TimeoutError` at `115 MB` | Switch to tiny **`u2netp.onnx` (`4.36 MB`)** — downloads in `2s`, cuts 10 photos cleanly in `17s`. Visually verify EVERY cutout on dark BG (`CUTOUTS_QA.jpg`). |

### Rule for Browser Subagent Security & Hygiene
- Never pass arbitrary host/workspace paths into a browser subagent.
- Always treat browser subagent claims as untrusted until verified against `BROWSER_HOST_FACTS` and downloaded image pixels via `read_file`.
- Pass `Model: "flash"` by default for browser subagents.

### Prompt Engineering Formula for Face-Locked Photoreal Stills
- Pass the **single cleanest, uncropped, glare-free real photo** (trim any edge border first — e.g. `4px` blue crop on `reference_face.png`).
- Specify camera/lens/stock (`ARRI Alexa LF, 50mm f/1.4, cinematic chiaroscuro, real skin pores, Kodak film grain`), **exact outfit**, **exact pose/props**, **vertical `9:16`**, and **explicitly forbid** sketch/cartoon/anime/text/watermarks/distorted hands.
- Generate **30–40% variety** in wardrobe & framing (snow coat, velvet blazer, leather jacket, crimson tuxedo, trench coat, rooftop sunrise, grand staircase, macro eyes, full-body back-view balcony, seated candlelit table) so rapid cuts feel like a full movie shoot.

---

## 1B. Step-by-Step ChatGPT Web, Gemini Web & Built-In `image-generator` Playbook

### Step 1 — Route Every Needed Asset to the Right AI Tool (Parallel Split)
Never waste scarce face-locked quota on empty backgrounds:
1. **Needs the real user's face/body (`R01–R12`)** -> **Built-in `image-generator`** ONLY (can accept local reference photo directly; run `3–5` parallel `invoke_subagent` calls, 1 distinct scene per subagent).
2. **Faceless 2K cinema B-roll & painted backgrounds (`B01–B07`, storm skies, palaces, meadows, stage lights)** -> **Gemini Web** + **ChatGPT Web** in **parallel** via `browser` subagents (`Model: "flash"`).
3. **Short looping atmospheric motion B-roll (fire, snow, lightning, stage fog)** -> **Gemini Web video generation** (ONLY faceless clips; always inspect for garbled AI text before editing — skip clips like `ai_video_clip.mp4`!).
4. **Live website / app UI screens** -> **Headless Chrome CDP** (never ask ChatGPT/Gemini to hallucinate UI screenshots!).

### Step 2 — Built-In `image-generator` Exact Workflow
- Pass the verified real reference photo path + strict face-lock prompt:
  ```text
  Create a photorealistic vertical 9:16 movie still of the exact man from the attached reference photo (keep 100% identical face structure, eyebrows, eyes, nose, lips, skin tone, hairline, constant neutral confident expression — NO cartoon/sketch/anime, NO expression warp).
  Wardrobe: [e.g., tailored black velvet blazer over crisp white unbuttoned collar shirt].
  Scene: [e.g., grand gilded European ballroom chandelier bokeh, warm golden tungsten key light, cool teal shadows].
  Camera: ARRI Alexa LF, 50mm f/1.4, natural skin pores, film grain, vertical 9:16.
  Exclude: text, logos, watermarks, extra limbs, distorted hands, blurred face.
  ```
- **Error Recovery:**
  - `HTTP 503` (transient capacity blip) -> retry that single scene once in a fresh subagent.
  - `HTTP 429` (quota exhausted, ~`4h51m` cooldown) -> stop calling `image-generator`, reuse already-verified face plates, and route ALL remaining faceless plates to Gemini Web / ChatGPT Web.

### Step 3 — Gemini Web (`browser` Subagent) Exact Workflow
- **NEVER ask Gemini Web to upload a local face photo** (`setInputFiles` / `fileChooser.setFiles` is blocked by protected authentication host policy: `NAVIGATION_NEEDS_PERMISSION`).
- Use Gemini Web strictly for **text-to-image faceless plates** (check signed-in state first; reuse the same idle browser subagent conversation ID via `send_message` for batches):
  ```text
  Generate a vertical 9:16 photorealistic cinema background plate (NO people, NO faces, NO text, NO logos):
  [e.g., opulent imperial Russian palace courtyard at night, swirling snow, distant golden fireworks in dark indigo sky, warm glowing lanterns on wet cobblestones, ARRI Alexa LF, shallow depth of field, moody obsidian and champagne gold grading].
  ```
- **Verified Download Workaround (when the Download button fails to persist files):**
  - Open the generated image / inspect `<img>` `src` inside the chat DOM -> grab the `https://lh3.googleusercontent.com/...` URL -> fetch full 2K resolution using `=d?authuser=<N>` or `=s0-d?authuser=<N>` suffix directly via browser download.
- **Mandatory Post-Processing After Every Gemini Image:**
  - Always apply **`trim_br=0.15`** (crops bottom-right `15%` width & height) BEFORE `fit_cover(W, H)` to completely eliminate Gemini's corner sparkle watermark!

### Step 4 — ChatGPT Web (`browser` Subagent) Exact Workflow
- **Check Login & Quota First:** Confirm the tab does NOT show `Log in` / `Sign up` and Free tier hasn't hit its daily image cap (Free tiers impose daily caps). If signed out or capped, pause and shift remaining plates to Gemini Web instead of looping.
- **Parallel Batching Pattern:** Spawn **1 browser subagent for Gemini Web** and **1 browser subagent for ChatGPT Web** simultaneously (`2` independent browser tasks, distinct non-overlapping shot IDs like `B01, B02, B03` -> Gemini and `B04, B06, B07` -> ChatGPT). Never send both to generate the same file.
- **Prompt Template (Faceless B-Roll):**
  ```text
  Photorealistic cinematic 9:16 vertical background plate, NO people, NO silhouettes, NO text, NO watermark:
  [e.g., dramatic crimson velvet theater stage bathed in hazy volumetric gold spotlights, dark obsidian shadows, moody wet wooden floorboards reflecting light, shot on 35mm anamorphic lens, rich film grain].
  ```
- **Verification:** Always verify every reported site/outcome against `BROWSER_HOST_FACTS`, then visually inspect every downloaded PNG via `read_file` before adding it to `bgs\`.

### Step 5 — Quota & Failure Fallback Tree
```text
Need image with real user face?
  -> Built-in image-generator
       |-- 503? -> Retry once
       |-- 429? -> Reuse approved R01..R12 / local photos (DO NOT upload face to Gemini Web auth page)
Need faceless cinema B-roll or painted BG?
  -> Gemini Web (trim_br=0.15)  ||  ChatGPT Web (parallel)
       |-- ChatGPT signed out / daily cap? -> Route all to Gemini Web
       |-- Gemini Download button silent? -> Fetch lh3.googleusercontent.com/...=d?authuser=<N>
       |-- Network drop mid-flight? -> Recover already-generated shots from Gemini "Recent chats"
Need short video motion clip (fire / storm / fog)?
  -> Gemini Web video (faceless ONLY) -> inspect EVERY frame for garbled AI text before use!
```

### Browser Subagent Hygiene
- Always pass `Model: "flash"` by default for browser subagents.
- Never pass arbitrary host/workspace paths into a browser subagent.
- Never kill idle browser subagents between follow-ups (`send_message` reuses their signed-in tab at zero token cost).

---

## 2. Complete Chat History Lessons (Every Real User Complaint -> Verified Fix)

### Case Study A — Narrative Couple Montage (`1280×720`, `16:9`)
1. **Unwanted Title Text / Subtitles:** User asked to remove `"unwanted intro title"` intro text and all subtitles -> deliver subtitle-free clean masters unless requested.
2. **Style Consistency ("Modern, Not Dated"):** Early stylized outputs drifted rustic/mismatched -> match clean modern cinematic polish; lock ONE approved reference face (`CUTOUTS_NO_HALO_CHECK.jpg`: rejected `0%` match, locked `100%` match).
3. **Zero Expression Warps:** User strongly rejected synthetic expression changes (`"do not add face expresion any where the constant face is ok"`) -> keep real faces **100% constant** with zero AI face morphing.
4. **No Fake Procedural Backgrounds:** User rejected flat ocean lines, window-block noise, blue sphere/tempo overlays, and red/green HTML filters -> replace every procedural fill with **real painted/photographed AI backgrounds** (`v5_bgs/`).
5. **Respect Emotional Context:** User caught a bonfire/pyre dusk image (felt like a funeral pyre for a living subject) -> moved bonfire plate to **OS Recycle Bin / Trash** and replaced with peaceful golden meadow (`golden_sunset_meadow.png`). Never use death/pyre/grief motifs for a living subject.
6. **Direct Original Plate Reuse:** Reuse original faceless scenes cleanly; only AI-generate scenes needing the user's real face/body.

### Case Study B — Photoreal Music Beat-Drop Reel (`1080×1920`, `9:16`)
1. **Photoreal Only (`V1`):** User rejected 2D sketch style -> strictly ARRI/DSLR movie stills (`R01–R12`) + real `B01–B07` B-roll.
2. **1:1 Triptych Aspect Fix (`V1`):** `R01`/`R05` stretched in triptych -> always compute exact slice width/height ratio (`640px` vertical slices).
3. **Retire Bad Cutouts (`V2 -> V3`):**
   - Top-left `B06` Polaroid overlay looked tacky -> removed.
   - `C07` cutout chopped hands/legs off the balcony railing -> **retired permanently; use FULL real `R07` only.**
   - `C12` cutout turned translucent/ghostly on dark BG -> **retired permanently; use FULL real `R12` only.**
   - Fused two-body diagonal split (`R10|R12` mismatched hands) -> never bisect two different body poses into one torso.
   - Diamond-shape mask disliked -> replaced with **4-way pure-architecture mirror kaleidoscope**.
4. **Kill Cheap Templates (`V3 -> V4 Ultra`):**
   - L-bracket HUD ticks, diagonal split divider lines, white-border cover-flow cards, and gold-bordered eye-band box ("range bar") all flagged as "poor template" -> replaced with radial zoom blur, velocity ramps, 2-frame warm silver-mono flashes (shadow floor `8`), DOF-matched cutouts (`C11` rim lowered `0.50 -> 0.22` in Versailles), and feathered **1:1** burning eyes double-exposure in `R07`'s twilight sky.
   - **Caught in Pre-QA:** `R08[430:1110]` resized straight to `(1080, 1920)` stretched vertically `2.82×` into fuzzy forehead -> fixed to **1:1 crop placed at `ey0 = 80` so irises land dead-center at `y=395`**.
5. **Dangerous VFX Fusion (`V5 Dangerous`):**
   - Picked song's highest-energy section (`145–179s`, `0.156 rms`, `0.091` peak bass at `166s` / reel `21.0s`), mastered `+3.5 dB @ 75 Hz`, `-13.5 LUFS`.
   - **Caught in Pre-QA:** `C02` placed over `R09` created a double-stacked head -> replaced `R09` with faceless `B04` + roaring `dragon_frames`.
   - **Caught in Pre-QA:** Sky eye glow (`lx=295, rx=785, iris_y=395`) blew out white -> switched sky eyes to `glow_col=None` natural poster blend; dialed `2.0s` macro gold eye glint down to `0.18 + 0.24*bass`.

### Case Study C — Dark-Luxury Brand / Website Story (`1080×1920`, `30.000s`)
1. **Use Real D-Drive Assets First:** Always audit user's existing site folder (`index.html`, `hero_frames`, `dragon_frames`, `horizontal_frames`, `faq_frames`, `android-chrome-512x512.png`, portfolio images) — real turnaround footage + real live UI screenshots destroy generic stock.
2. **Reject Bad AI Videos:** `ai_video_clip.mp4` had garbled AI text (`"GarbledBrand"`, `"BrokenCTA"`) -> skipped completely.
3. **Font Glyph Trap:** `Impact.ttf` dropped `₹` blank; `Orbitron.ttf` rendered `→` as `□` -> switched to `RS.1K+ | RS.5K+ | RS.50K+` (with `F_PRICE=46` padding inside scrim) and `CITY TO WORLD`.
4. **Zero Text Overlap on Logo Reveals:** Dim (`48%`) + blur (`21px`) UI screenshot background behind glowing transparent Brand Crown logo so hero headline doesn't fight the logo.
5. **No Flat Clipped Portfolio Splits:** Replaced clipped Hindi `CLIPPED_TEXT_SHOT` and flat blue `APP_CARD` fill with gorgeous dark mountain `PORTFOLIO_HERO` + angled 3D floating `APP_CARD` card.
6. **Zero-Scale Crash (`cv2.resize`):** At `u=0.0`, `ease_exp_snap(0.0) == 0.0` crashed `place_ui_slab_3d` at frame `354` -> always guard `if scale < 0.02 or opacity <= 0.01: return canvas` and `max(4, ...)` + run `--check` across ALL boundary frames!
7. **Sneaky `_seq_cache` 40-Char Prefix Bug:** `seq_list[0][:40]` matched `"<PROJECT_WEBSITE_DIR>"` across all 4 frame folders (`hero`/`dragon`/`horz`/`faq`), silently pulling Stallion/Dragon at `4.40s`/`5.83s` instead of Founder's shades turnaround -> **ONLY caught by inspecting the final rendered MP4 QA sheet!** Fixed to `key = seq_list[idx]`.

## 3. Universal Production Checklist (Every Video, Every Time)
- [ ] Store project inside `<WORKSPACE>/<project-name>\` (never permanently delete files).
- [ ] Audit ALL existing local assets + live HTML/site files before generating anything new.
- [ ] Choose unmuted, drop-rich audio (`subbass/rms >= 0.75` for phonk), master `-13.5 LUFS`, export `beats` + `bass_30`.
- [ ] Visually verify logo alpha + `rembg` cutouts on dark BG (`CUTOUTS_QA.jpg`); retire any clipped/translucent cutout.
- [ ] Run `--preview` (`22–24` tiles) -> inspect via `read_file` (glyphs, overlaps, double-heads, aspect stretch, eye glare, limbs).
- [ ] Run `--check` across EVERY act/cut boundary frame (`t_cut - 1/30`, `t_cut`, `t_cut + 1/30`).
- [ ] Full encode `libx264 crf 17 yuv420p -r 30 -video_track_timescale 15360` + `aac 192k 48kHz +faststart`.
- [ ] Run `ffprobe -count_frames` (`nb_read_frames == DUR * 30`) + PTS seam check (if spliced).
- [ ] Extract `24`-frame QA sheet **directly from final MP4** -> inspect via `read_file` BEFORE replying!
