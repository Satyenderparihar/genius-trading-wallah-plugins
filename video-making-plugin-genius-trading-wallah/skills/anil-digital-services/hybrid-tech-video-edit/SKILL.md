---
name: hybrid-tech-video-edit
description: Production-ready, 8GB-RAM-friendly Automated Hybrid Tech Video Editing Pipeline combining Remotion, Faster-Whisper, and FFmpeg with strict Dual-Mode visuals (Mode A Monochrome Editorial Motion Graphics + Mode B Gamified Tech-Documentary). Use when setting up or rendering YouTube long-form (1920x1080) or Shorts (1080x1920) hybrid tech explainers, comparisons, or screen-recording documentaries.
---

# Hybrid Tech Video Edit (`Remotion + Faster-Whisper + FFmpeg`)

Automated zero-manual-editing hybrid video pipeline optimized for **8GB RAM Windows/Mac laptops** (and modular Remotion rendering at 30fps).

## Core Dual-Mode Rule

- **Never mix Mode A (light) and Mode B (dark) themes inside the same frame.** Always use clean slide or masked transitions between modes.
- **Trigger a visual change every `1.5` to `3.5` seconds.** Never leave a screen recording static for more than `4` seconds.
- **Readability Over Video:** Apply `55–70%` dark vignette + subtle Gaussian blur behind floating text/cards over footage.
- **HUD Restraint:** Maximum `2` UI overlays on screen at once.

---

## Visual Mode A — Monochrome Editorial Motion Graphics

Use for hooks, intros, concept explanations, workflow diagrams, and outros.

- **Palette:** Studio off-white background (`#F4F4F6` to `#FFFFFF`) with soft horizon gradient, deep charcoal text (`#111111`), muted grey giant background keywords (`#D8D8DC`), selective brand icon colors.
- **3-Layer Typography:** Giant low-opacity uppercase sans-serif background word + bold condensed foreground (`Inter Black` / `Montserrat ExtraBold`) + italic serif connectors (`Playfair Display Italic`).
- **Components (`remotion-studio/src/components/`):**
  - `ModeABackground.tsx`: Studio `#F4F4F6 -> #FFFFFF` radial/linear horizon backdrop.
  - `ThreeLayerTypography.tsx`: Depth-layered giant keyword + punchy headline + italic serif connector.
  - `GlossyIconTile.tsx`: 3D rounded glossy app icon tiles (`border-radius: 24px`, spring `damping: 12, stiffness: 180`).
  - `WorkflowNodes.tsx`: Schematic tracks (`MG`, `V1`, `A1`) & `Input -> AI -> Output` node diagrams.
  - `PillCaptions.tsx`: Bottom-center word-level pill captions synced to `timeline.json`.

---

## Visual Mode B — Gamified Tech-Documentary

Use for live tests, screen recordings, comparisons, data stats, and verdicts.

- **Palette:** Deep Navy Blue (`#0F172A` and `#13203E`), Warm Gold (`#F5C542`), Crisp White (`#FFFFFF`), Alert Red (`#DC2626`).
- **Typography:** Bold uppercase `Montserrat ExtraBold` headers + `JetBrains Mono` for timers, source pills, and ticket metadata.
- **Components (`remotion-studio/src/components/`):**
  1. `CutoutPresenter.tsx`: Transparent PNG presenter sliding into lower corner with drop shadow and spring physics synced to voiceover tone (`pointing`, `thinking`, `surprised`, `smiling`, `thumbs_up`, `warning`).
  2. `MiniScoreboardHUD.tsx`: Persistent top-right compact HUD (`SIDE A | 0 - 0 | SIDE B`).
  3. `FullScoreboardFlip.tsx`: Full-screen 3D flip-card scoreboard between rounds.
  4. `BriefTicketCard.tsx`: Round-opening ticket (`ROUND X / N`) with barcode accent and typewriter text.
  5. `SurgicalScreenZoom.tsx`: Smooth 2D/3D camera zoom on screen recordings with `#F5C542` bounding boxes, underline highlights, corner source pills (`OUR TEST`), and timer badges (`~37 SEC`).
  6. `ComparisonProof.tsx`: Glowing gold vertical before/after wipe slider + macro zoom loupe box.
  7. `VerdictStamp.tsx`: Angled rubber-stamp slam (`PASS / SEND TO CLIENT` in gold/navy or `FAIL / HUMAN NEEDED` in `#DC2626`).
  8. `ProgressChecklist.tsx`: Top numbered progress bar (`01` to `05`) and animated takeaway checklist.

---

## Mandatory SFX Sync Map

Drop audio clips into `assets/sfx/` and attach the exact SFX tag per beat in `timeline.json`:
- `whoosh.mp3` — mode transitions & card slides
- `pop.mp3` / `click.mp3` — icons, highlights, checklist ticks
- `stamp_thud.mp3` — Mode B verdict slams
- `scoreboard_flip.mp3` — round transitions & score updates
- `bass_riser.mp3` — big reveals & cliffhanger hooks

---

## Quick Setup & Daily 3-Step Workflow

### Step 1 — Bootstrap Workspace & Remotion Studio
Run the bundled workspace scaffolder inside your target project directory:

```bash
python3 scripts/setup_workspace.py
cd remotion-studio && npm install
npx tsc --noEmit
```

*(Creates `assets/{voiceover,screen-recordings,cutouts,sfx,broll}`, `scripts/`, `remotion-studio/`, `out/`, plus `remotion.config.ts` with `concurrency: 2, jpegQuality: 80` and compositions `YouTubeLong` `1920x1080` + `YouTubeShorts` `1080x1920` at `30fps`.)*

### Step 2 — Auto-Transcribe Voiceover (`int8` CPU-Safe)
Drop your `.mp3` or `.wav` voiceover into `assets/voiceover/`, then run:

```bash
python3 scripts/transcribe.py
```

This runs `faster-whisper` (`small` or `base`, `compute_type="int8"`) with `word_timestamps=True` and writes `remotion-studio/src/data/timeline.json` (`fps: 30`, `words[]`, and 2.5–4s `scenes[]`).

### Step 3 — Map Scenes & Render
1. Customize each entry in `remotion-studio/src/data/timeline.json` (`mode`, `component`, `cutoutPose`, `sfx`, `text`, optional `screenRecording` / `verdict`).
2. Render 8GB-RAM-safe MP4:

```bash
cd remotion-studio
npx remotion render YouTubeLong ../out/final.mp4 --concurrency=2 --jpeg-quality=80
# Or vertical Shorts:
npx remotion render YouTubeShorts ../out/shorts.mp4 --concurrency=2 --jpeg-quality=80
```

See [MASTER_SETUP_PROMPT.md](references/MASTER_SETUP_PROMPT.md) for the complete reference specification.
