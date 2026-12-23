# Dangerous VFX Editor Skill

A production-tested **anti-template** AI Agent Skill (`SKILL.md` + deep technical references + Python/OpenCV/NumPy/FFmpeg cookbook) for building **unique, high-impact Reels, Stories, Shorts, and promo videos** — enforcing a fresh **`CREATIVE_DNA.json`** per project across **8 audio worlds**, **8 color grading worlds**, **6 editing archetypes**, **48 named VFX/transitions** (both organic non-diagonal & aggressive blade/glitch sets), **12 cropping styles**, **2.5D multi-plane alive-motion depth**, and parallel multi-AI orchestration.

> Built for **Google Antigravity**, **Claude Code**, **Cursor**, **Codex**, or any agent framework supporting `SKILL.md` directories — and equally useful as a standalone reference for **After Effects, CapCut, Premiere Pro, DaVinci Resolve**, and **Python/FFmpeg** editors.

## What's Inside

```text
dangerous-vfx-editor/
├── SKILL.md                                    # Master v2.0 anti-template agent skill
├── README.md                                   # Repo overview & quick start
├── LICENSE                                     # MIT License
├── requirements.txt                            # Python dependencies
├── .gitignore                                  # Ignores renders, caches, audio/video binaries & secrets
├── examples/
│   └── template_reel.py                        # Minimal runnable starter engine (--preview / --check / render)
└── references/
    ├── creative_variety_engine.md              # Mandatory CREATIVE_DNA.json, 8 audio worlds, 8 palettes, 6 archetypes
    ├── effects_transitions_encyclopedia.md     # 48 named VFX/transitions (organic non-diagonal + blade + 2.5D depth)
    ├── cropping_framing_masking_guide.md       # 12 cropping styles, 9:16 safe-zone pixel map, cutout QA & rim-lights
    ├── vfx_numpy_cookbook.md                   # Verified Python/OpenCV/NumPy/FFmpeg VFX, 8-palette & depth engine
    ├── ai_pipeline_and_lessons.md              # ChatGPT, Gemini, image-gen, CDP & yt-dlp parallel orchestration playbook
    └── 80_plus_video_catalog.md                # 117 real YouTube VFX/editing videos indexed across 10 disciplines
```

## Key Highlights (v2.0 — Anti-Template Creative Director)

- **Mandatory `CREATIVE_DNA.json` (Zero Cookie-Cutter Videos):** Picks a fresh non-repeating combination per video across **8 Audio Worlds** (never repeating the same song), **8 Color Worlds** (`noir_blood`, `cyber_acid`, `arctic_steel`, `tokyo_neon`, `desert_amber`, `emerald_velvet`, `silver_gelatin`, `obsidian_gold`), **6 Editing Archetypes** (One-Take Morph, Kinetic Editorial + Behind-Subject Depth Type, Analog Thriller, Geometric Portal, Split-Reality Dual Timeline, or Aggressive Phonk Blade), **6 Typography Personalities**, and **100% topic-specific B-roll**.
- **48 Named Effects, VFX & Transitions:** Diagonal/blade/phonk tools **plus** 10 organic non-diagonal & alive-motion VFX (`Iris Portal Wipe`, `Text-Knockout Zoom-Through`, `Behind-Subject Depth Typography`, `Step-Print Ghost Trail`, `Organic Film Burn`, `Liquid Displacement Warp`, `Split-Door Gate`, `Match-Cut Silhouette Morph`, `Paper-Rip Tear`, `2.5D Multi-Plane Depth Dolly`).
- **12 Cropping, Framing & Masking Styles:** Full `1080×1920` safe-zone pixel map, `16:9 → 9:16` conversion checklist, `1:1` sky double-exposure alignment, `rembg` (`u2netp`) batch cutout QA, environment-matched rim-light strength (`0.22–0.62`), and font glyph safety rules.
- **Audio Drop Selection & 30fps Envelope:** Automated `scipy` sub-bass drop scanner, `-13.5 LUFS` FFmpeg mastering chain, and per-frame `bass_30` array driving shakes, glows, zooms, and glitches strictly on real kicks.
- **Multi-AI Parallel Workflow:** Exact prompts, fallback trees, and real-world workarounds for combining built-in image generators, **Gemini Web** (text-to-image faceless plates + sparkle trim), **ChatGPT Web** (parallel B-roll fallback), **headless Chrome CDP** (pixel-crisp website screenshots), and **`yt-dlp`**.
- **117 Indexed Reference Videos:** Real YouTube video IDs, channels, durations, and category takeaways spanning 10 editing disciplines (plus description notes for the top lead video per category).

## Install as an Agent Skill

### Option A — Google Antigravity
Copy this entire folder into your global or workspace skills directory:
- **Windows:** `%USERPROFILE%\.gemini\config\skills\dangerous-vfx-editor\`
- **macOS / Linux:** `~/.gemini/config/skills/dangerous-vfx-editor/`

### Option B — Other AI Coding Agents
Drop `dangerous-vfx-editor/` into your agent's configured `skills/` directory (keeping `SKILL.md` at the root of the folder and `references/` beside it).

## Install Python Dependencies (Optional — For Code Rendering)

Requires **Python 3.10+** and **FFmpeg** on your `PATH`:

```bash
pip install -r requirements.txt
```

## Quick Start (`examples/template_reel.py`)

```bash
# 1. Inspect a 9-tile pre-render contact sheet (fast, catches crop/glyph issues)
python examples/template_reel.py --hero hero.jpg --bg bg.jpg --audio drop.wav --out out.mp4 --preview

# 2. Assert every transition boundary frame passes (zero resize/alpha crashes)
python examples/template_reel.py --hero hero.jpg --bg bg.jpg --audio drop.wav --out out.mp4 --check

# 3. Render full 1080x1920 30fps H.264 MP4 (+faststart)
python examples/template_reel.py --hero hero.jpg --bg bg.jpg --audio drop.wav --out out.mp4
```

## Mandatory QA Workflow

Before sharing any rendered edit:
1. Run `--preview` and visually inspect the contact sheet (check crops, limbs, watermarks, font glyphs, text overlap).
2. Run `--check` across every exact cut boundary frame (`t_cut - 1/30`, `t_cut`, `t_cut + 1/30`).
3. Verify output with `ffprobe -select_streams v:0 -count_frames` (`nb_read_frames == DUR * 30`) and inspect a contact sheet extracted **directly from the final MP4**.

## Honest Scope Note

The 117-video catalog indexes real YouTube video metadata (IDs, titles, durations, channels) across 10 editing disciplines plus fetched descriptions/view counts for the top representative video in each discipline, synthesized together with technical NLE/VFX breakdowns and verified Python/FFmpeg production tests. It does not claim frame-by-frame visual watching of all 117 videos.

## License

[MIT](./LICENSE) — free to use, modify, fork, and share.
