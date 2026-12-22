# MASTER SETUP PROMPT: Automated Hybrid Tech Video Editing Pipeline (Remotion + Faster-Whisper + FFmpeg)

Set up a complete, production-ready, zero-manual-editing video pipeline optimized for an 8GB RAM Windows/Mac laptop.

- **Core Tools:** Node.js (LTS) + npm, Python 3.10+ + pip, Git, FFmpeg (`ffmpeg` + `ffprobe`), `yt-dlp`, `faster-whisper`.
- **Workspace Structure:** `assets/{voiceover,screen-recordings,cutouts,sfx,broll}`, `skills/hybrid-tech-video-edit/`, `scripts/`, `remotion-studio/`, `out/`.
- **Dual-Mode Visual Rulebook:**
  - **Mode A (Monochrome Editorial Motion Graphics):** `#F4F4F6 -> #FFFFFF`, `#111111`, `#D8D8DC`, 3-layer typography, `GlossyIconTile`, `WorkflowNodes`, `PillCaptions`.
  - **Mode B (Gamified Tech-Documentary):** `#0F172A` & `#13203E` navy, `#F5C542` gold, `#DC2626` red, `CutoutPresenter`, `MiniScoreboardHUD`, `FullScoreboardFlip`, `BriefTicketCard`, `SurgicalScreenZoom`, `ComparisonProof`, `VerdictStamp`, `ProgressChecklist`.
- **8GB RAM Remotion Defaults:** `concurrency: 2`, `jpegQuality: 80`, `YouTubeLong` (`1920x1080`, `30fps`), `YouTubeShorts` (`1080x1920`, `30fps`).
