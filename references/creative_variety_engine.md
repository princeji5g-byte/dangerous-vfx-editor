# Creative Variety Engine (Anti-Template System — Zero Repeated Videos)

> **Why this file exists:** If an editor uses the same song, same obsidian/gold/cyan palette, same diagonal slash + X-shatter + matrix, and same 6-act blueprint twice, viewers immediately feel *"this is just a photo dropped into a template."*
> **Rule:** Every new video MUST generate a fresh **`CREATIVE_DNA.json`** choosing a **unique combination** across all 7 independent axes below — **never repeating the previous video's Audio World, Palette, Archetype, or primary Transition Trio.**

---

## Mandatory Pre-Flight: `CREATIVE_DNA.json`

Write this file inside `<project-name>/src/CREATIVE_DNA.json` **before** sourcing audio or writing a single frame of render code:

```json
{
  "project_id": "unique-project-slug",
  "previous_dna_avoided": {
    "audio_genre": "<last video genre>",
    "palette": "<last video palette>",
    "archetype": "<last video archetype>",
    "primary_transitions": ["<last t1>", "<last t2>"]
  },
  "audio_world": "<pick 1 of 8 below — NEVER reuse last track>",
  "track_query": "<fresh yt-dlp / stock search matching THIS topic mood>",
  "palette": "<pick 1 of 8 below>",
  "archetype": "<pick 1 of 6 below>",
  "primary_transitions": ["<3-4 matching transitions — NOT all 48!>"],
  "typography_mode": "<pick 1 of 6 below>",
  "motion_strategy": "<video clips | 2.5D multi-plane depth | behind-subject text | step-print echo | displacement warp>",
  "topic_specific_broll": ["<3-5 motifs native to THIS subject only — zero recycled motifs>"]
}
```

---

## Axis 1 — 8 Distinct Audio Worlds (NEVER Hardcode One Song!)

Always discover a **brand-new track** tailored to the project's mood, energy, and license needs (for business/commercial uploads, search `no copyright` / `royalty free`!).

| Audio World | BPM | Sub-Bass Band | Fresh Search Query Formula | Best Fit |
|---|---|---|---|---|
| **1. Drift / Dark Phonk** | `90–108` | `35–125 Hz` | `"no copyright aggressive dark phonk cowbell edit"` | Night cars, dark flex, intense promo |
| **2. Brazilian Funk / Montagem** | `125–140` | `40–130 Hz` | `"royalty free brazilian funk montagem bass drop"` | Ultra-fast kinetic fashion, streetwear, hype reels |
| **3. Dark Trap / UK Drill** | `138–150` | `32–110 Hz` | `"no copyright dark uk drill 808 slide beat"` | Tech reveal, bold founder intro, luxury brand |
| **4. Cyberpunk Industrial / Midtempo** | `100–124` | `38–135 Hz` | `"copyright free midtempo cyberpunk dark bass trailer"` | SaaS, AI, Web3, gaming, futuristic products |
| **5. Orchestral Hybrid Trailer** | `80–115` | `40–150 Hz` | `"royalty free epic hybrid trailer braam riser percussion"` | Grand story, cinematic hero, film reveal |
| **6. Moody Night-Drive R&B / Synth** | `75–95` | `45–130 Hz` | `"no copyright dark moody synthwave night drive beat"` | Luxury lifestyle, editorial portraits, slow burn |
| **7. Classic Disco / Rock / Folk Flip** | `116–134` | `45–155 Hz` | Topic-specific licensed song or remix (pick **different window** each edit!) | Iconic song edits, nostalgia, cultural reels |
| **8. High-Speed DnB / Breakbeat** | `165–176` | `42–130 Hz` | `"copyright free liquid dark dnb breakbeat edit"` | Sports, rapid UI montage, gaming highlights |

**Anti-Repeat Audio Rule:** Before choosing a track, verify its filename/ID differs from every prior project in `<WORKSPACE>`. Match `min_gap` in `find_peaks` to BPM (`0.55 * 60 / BPM`).

---

## Axis 2 — 8 Distinct Color Grading Worlds

Never default to Obsidian + Gold + Cyan every time! Pick the world matching the **brand / song / mood** (parameterized via `color_world_grade(fr, world)` in `vfx_numpy_cookbook.md`):

| Palette Name | Base / Shadows | Primary Accent | Secondary / Highlight | Visual Vibe |
|---|---|---|---|---|
| `noir_blood` | `#090909` | `#D91E2A` (blood crimson) | `#ECE6DC` (warm bone) | Thriller, horror, prestige drama |
| `cyber_acid` | `#05070B` | `#B7FF00` (acid lime) | `#FFFFFF` (chrome white) | Streetwear, sport tech, disruptive startups |
| `arctic_steel` | `#0A111A` | `#8AD8FF` (glacier ice) | `#F0F6FC` (frost white) | Clean SaaS, winter, minimal luxury |
| `tokyo_neon` | `#0B0614` | `#FF2E93` (magenta) | `#00F0FF` (electric cyan) | Nightlife, gaming, music festivals |
| `desert_amber` | `#120B06` | `#FF8C24` (burnt amber) | `#F5D6A8` (sand cream) | Travel, automotive, cinema warmth |
| `emerald_velvet` | `#06110C` | `#16E07B` (emerald) | `#D8FFE9` (mint glow) | Finance, AI, nature-tech, heritage |
| `silver_gelatin` | `#040404` | `#A8A8A8` (graphite) | `#FFFFFF` (pure silver) | Documentary, timeless editorial B&W |
| `obsidian_gold` | `#050505` | `#D4AF37` (champagne gold) | `#00D4FF` (cyan) | Classic luxury (**max 1 in 8 videos!**) |

---

## Axis 3 — 6 Completely Different Editing Archetypes

Stop using the same 6-act X-shatter sequence! Pick the **archetype** first:

1. **Archetype A — Continuous One-Take Morph** *(Fluid, zero-template)*
   - Structure: Continuous camera push/pull -> object/shadow occlusion wipes -> `whip_pan` / `iris_portal_wipe` through dark doorways/eyes -> seamless loop back to frame `0`.
   - Zero X-shatter, zero diagonal matrix, zero heavy text boxes.
2. **Archetype B — Kinetic Editorial Magazine (Swiss Grid + Depth Type)**
   - Structure: Bold clean solid/textured backdrop -> **oversized typography moving *behind* the subject cutout** (`bg -> giant scrolling word -> foreground cutout -> tiny metadata tag`) -> rhythmic asymmetrical grid snaps -> `split_door_wipe` reveals.
   - Zero horror flashes, zero neon blades! Feels like Nike / Apple / Vogue.
3. **Archetype C — Analog / Found-Footage Thriller**
   - Structure: Slow creeping Ken Burns + `step_print_echo` dream trails -> `film_burn_transition` light leaks -> `liquid_warp` heat-haze distortion -> archival grain + subtle jitter -> abrupt silent hard-cut ending.
   - Uses organic amber/crimson light leaks instead of digital RGB slices.
4. **Archetype D — Geometric Portal & Shape Engine**
   - Structure: Expanding circular `iris_portal_wipe` / arched window masks / text-as-window zoom-throughs where the next scene lives *inside* a shape or pupil of the current scene, pulling viewer straight through.
   - Zero diagonal blades — feels like A24 / luxury architecture trailers.
5. **Archetype E — Split-Reality Dual Timeline**
   - Structure: Top/bottom or left/right synchronized narrative panels (`Before / After`, `Day / Night`, `Code / Live UI`, `Calm / Chaos`), dynamically trading height/width ratio on the beat before merging full-screen at climax.
6. **Archetype F — Aggressive Phonk Blade & Shatter**
   - Structure: Tension vacuum -> diagonal laser crack -> X-shatter -> counter-scrolling diagonal ribbons -> haunted eye flash (**use ONLY when user explicitly asks for a dark phonk / blade / haunted edit — NOT as the default for every reel!**).

---

## Axis 4 — Transition Family Pairing Matrix (Pick 3–4 Max Per Video!)

Never dump every effect into one video (creates noisy template soup!). Pair transitions cleanly:

- **One-Take / Portal:** `iris_portal_wipe` + `match-cut whip` + `radial_zoom_blur` + `luma sky reveal`
- **Editorial / Brand / UI:** `behind_subject_text` + `split_door_wipe` + `place_slab_3d` + crisp hard cut
- **Analog / Thriller / Cinema:** `film_burn_transition` + `step_print_echo` + `liquid_warp` + `mono_chrome_hit`
- **High-Energy Street / Funk:** `velocity_ramp` + `paper-rip tear` + `bass zoom pump` + `halftone/flash reset`
- **Phonk / Haunted Blade:** `diagonal_slash_wipe` + `x_shatter_split` + `pixel_melt_datamosh` + `haunted_invert_flash`

---

## Axis 5 — Alive-Motion Rules (End the "Static Photo in Template" Look!)

Every single shot containing a still image **MUST** include **at least 2 organic motion layers** — never just a flat image inside a sliding border:
1. **2.5D Multi-Plane Depth Separation:** Separate `bg` (blur + scale `1.0 → 1.18`, shift `-dx`), `mid atmosphere` (fog / light rays / particles drifting at `0.5×` speed), `subject cutout` (scale `1.0 → 1.07`, shift `+dx`), and `foreground occlusion` (passing blurred shadow / spark / giant text behind OR in front!).
2. **Real Motion Clips First:** Prefer actual moving video footage, screen-recorded real scrolling UI, real parallax clips, or turnaround frame sequences over still photos wherever available.
3. **Typography Integrated Into Scene Depth:** Layer giant display text **BETWEEN** the background and the foreground cutout (`render_bg -> draw_text -> anchor_cut`) so the person physically stands *in front of* the title!
4. **Organic Optical Behavior:** Real camera inertia (`ease_io` settle, never linear slide), micro breathing float (`sin(t * 0.9)`), dynamic lighting shifts synced to audio energy (`bass_30` drives real rim intensity/bloom, NOT just shaking the whole rectangle!).
5. **Visual Continuity Over Random Chaos:** Vary shot scale on every cut (**Wide -> Medium -> Extreme Macro -> Detail -> Wide**), matching direction of motion across cuts (if Shot A pans right, Shot B enters moving right!).

---

## Axis 6 — 6 Typography Personalities

| Mode | Font Character | Placement | Best Archetype |
|---|---|---|---|
| `brutalist_wide` | Heavy extended uppercase (`Syne` / `Syncopate` / `Archivo Black`) | Asymmetric left/edge-bleed | Acid Chrome / Funk / Tech |
| `editorial_serif` | High-contrast italic serif (`Playfair Display` / `Instrument Serif` / `Georgia`) | Generous whitespace, minimal tracking | Luxury Fashion / Narrative |
| `mono_terminal` | Crisp monospace (`Consolas` / `Space Mono`) | Small corner labels, typewriter snap | Dev / AI / Found-Footage |
| `hollow_outline` | Thick stroke outline, transparent fill | Stacked repeating behind subject | Streetwear / Hype / Sports |
| `behind_subject` | Giant solid headline clipped behind cutout head/shoulders | Dead-center `y = 28–58%` | Brand Promo / Creator Intro |
| `pure_cinema` | **Zero on-screen text** (let visuals & sound speak) | None | Music Reels / Trailers / Mood Edits |

---

## Axis 7 — Topic-Specific Visual Metaphor Rule

- **Tech / Website / App:** Real scrolling UI captures, crisp glass wireframes, cursor click ripples, code-to-product morphs, dark studio workspace lighting — **NO random dragons or storm horses!**
- **Automotive / Speed:** Wet asphalt reflections, headlight lens flares, tachometer sweeps, road-line motion blur, metallic chrome sheen.
- **Fashion / Personal Brand:** Editorial studio backdrops, dramatic architectural shadows, tailored wardrobe variety, behind-subject magazine headlines, analog film texture.
- **Sports / Gym:** High-contrast sweat/chalk particles, stark rim lighting, rhythmic step-print impact echoes, brutalist acid/silver palette.
- **Travel / Culture / Documentary:** Golden-hour amber/teal skies, atmospheric dust/clouds, warm organic film burns, wide-to-detail match cuts.
- **Mythology / Fantasy / Dark Lore:** *Only here* do fire, storm beasts, lightning skies, and crimson occult flares belong.
