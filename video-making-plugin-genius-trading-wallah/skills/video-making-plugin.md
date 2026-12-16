---
name: video-making-plugin
description: Alias launcher for video-making — displays all 12 Genius Trading Wallah video-making skills and opens the interactive selection popup whenever the user types /video-making-plugin.
---

# Genius Trading Wallah — Video Making Plugin Launcher (`/video-making-plugin`)

Behave identically to `video-making`:
1. Display the complete 12-skill reference table (`horror-2d-animation`, `3d-shorts-skill`, `story-shorts-3d`, `money-explainer-reels`, `kids-motivation-2d`, `documentary-2d-animation`, `hindi-historical-documentary-neon4`, `evidence-board-doc`, `mystery-documentary-skill`, `growkaz-cutout-tales`, `shadow-puppet-theatre`, `video-tools-installer`).
2. Immediately open `ask_question` with all 12 skills when available.
3. Once chosen, call `get_skill` on that skill name and run Stage 1 immediately with full self-healing autopilot.
