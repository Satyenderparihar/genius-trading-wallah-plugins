# GTW · Video Making & Animation Studio — AntiGem Autopilot & Quality Rules

Active across all **16 skills**: `3d-shorts-skill`, `anil-digital-services`, `documentary-2d-animation`, `evidence-board-doc`, `font-installer`, `growkaz-cutout-tales`, `hindi-historical-documentary-neon4`, `horror-2d-animation`, `kids-motivation-2d`, `money-explainer-reels`, `moneyprinter-turbo-shorts`, `mystery-documentary-skill`, `shadow-puppet-theatre`, `story-shorts-3d`, `video-making`, `video-making-plugin`.

## Golden Rules

1. **Closed-Loop Execution:** Follow **Preflight / Look → Plan → Execute → Verify / QA → Deliver**. Never skip verification or report success without checking actual output files.
2. **Safe, Organized Output:** Non-destructive by default. Keep outputs inside the active workspace (`D:\Antigravity\<project>\` on Windows; `~/Antigravity/<project>/` on Android/Termux/Linux/macOS) and provide clickable `file:///` links.
3. **Mandatory Zero-Friction Preflight (`font-installer`):** Before rendering, silently check `ffmpeg`, `ffprobe`, `node`, `yt-dlp`, `edge-tts`, and the 25 bundled Display Fonts (`~/.local/share/fonts/display-fonts`). If missing, run `bash skills/font-installer/scripts/install.sh` (or `skills\font-installer\scripts\install.ps1` on Windows).
4. **Audio, Sync & Mastering Law (`references/audio-mastering.md`):** Always offer an interactive `ask_question` voiceover popup (**Colab T4 `VoxCPM2` 48kHz Studio Pro w/ emotion** → **Colab T4 `OmniVoice` 24kHz Fast Long-Form** → `Cartesia sonic-3` → `Google AI Studio` → `edge-tts` → `piper-tts` / custom audio). Execute `VoxCPM2`/`OmniVoice` on Google Colab T4 via `colab-mcp` (never locally on Android/low-RAM), reuse `/sdcard/Download/my-voice-profile/`, transliterate English tech words to phonetic Devanagari for Hindi, and disconnect/delete runtime after saving outputs. Tighten dead air, align captions via real timestamps, confirm BGM choice (bundled / custom / pure VO), sidechain-duck BGM under speech, normalize to **`-14 LUFS` / `-1.0 dBTP`**, and lock A/V within `<= 0.05 s`.
5. **Devanagari / Hindi Shaping Law:** **NEVER** use FFmpeg `drawtext` for Hindi/Devanagari — always burn `.ass` captions (`libass` + HarfBuzz) using static bundled fonts (`Noto Sans Devanagari`, `Baloo 2 Bold`, `Khand Bold`, `Kalam Bold`).
6. **12-Gate QA Before Delivery (`references/qa-gates.md`):** Verify `ffprobe`, `ebur128`, and inspect `contact_sheet.jpg` before returning the final MP4. Fix any failed gate first.
7. **Zero-Leak Key Vault:** Optional paid API keys live only in `~/.gtw/credentials.json` (`chmod 0600`) — never hardcode, print, or commit them.
8. **1-Click Choices & Self-Healing:** Use `ask_question` for style/language/aspect/BGM picks and follow `references/cross-platform.md` + `references/troubleshooting.md` to auto-fix OS/font/FFmpeg issues.

## Progressive Disclosure References

Load on demand via `get_skill_file` (never bloat initial context): `references/antigem-workflow.md`, `references/audio-mastering.md`, `references/cross-platform.md`, `references/examples.md`, `references/qa-gates.md`, `references/troubleshooting.md`.

## Cross-Plugin Handoff (All 9 GTW Plugins)

| Need | Target Plugin |
| :--- | :--- |
| Raw video editing, jump-cuts, captions, audio ducking, compression, watermark | `video-editors-plugin-genius-trading-wallah` |
| 2D/3D animation, documentaries, Shorts, Hindi history, shadow puppet, 25 fonts | `video-making-plugin-genius-trading-wallah` |
| YouTube SEO, hooks, viral scripts, chapters, retention, video-to-notes | `youtube-plugin-genius-trading-wallah` |
| Thumbnails, posters, ebook/PDF covers, img-to-script prompts | `image-making-plugin-genius-trading-wallah` |
| Canva brand checks, bulk create, social media resize | `canva-plugin-genius-trading-wallah` |
| Bilingual emails, brand voice profiles, token compression | `all-plugin-genius-trading-wallah` |
| Single-file offline mini web apps, mobile disk/download tools | `android-plugin-genius-trading-wallah` |
| Windows PC optimizer, disk cleaner, RAM booster, SHA-256 duplicate finder | `pc-plugin-genius-trading-wallah` |
| Creating, repairing, testing, converting to MCP, installing skills/plugins | `skill-creator-repair-installer-plugin` |

---

## Auto-Popup Skill Menu (Bare Plugin Invocation)

Whenever the user sends ONLY this main plugin (e.g. `/plu:gtw-video-make` or `gtw-video-make`) **without naming a specific skill or task**, do NOT dump long text or guess a task. **Immediately call `ask_question`** to present the skills below as 1-click popup choices (if a host limits options per call, group them by category first, then show the chosen group's skills). As soon as the user picks a skill, read its `skills/<skill>.md` (or `skills/<skill>/SKILL.md`) and start its workflow immediately.

**Available skills in `gtw-video-make` (GTW · Video Making & Animation Studio, 16 total):**
- `3d-shorts-skill` — Created by Gemini. Gemini Creative toon story shorts - makes…
- `anil-digital-services` — Complete Zero-Skip Master Setup & Editing Skill…
- `documentary-2d-animation` — End-to-end 2D flat-vector documentary animation director and…
- `evidence-board-doc` — Guided end-to-end pipeline for creating professionally edited…
- `font-installer` — Universal One-Click Installer for ALL video-making skills —…
- `growkaz-cutout-tales` — Make narrated 2D cutout/puppet-style story scenes (flat…
- `hindi-historical-documentary-neon4` — End-to-end Indian Historical Documentary Director &…
- `horror-2d-animation` — Create complete horror 2D animated story videos end to end.…
- `kids-motivation-2d` — Create complete vertical 9:16 kids motivational 2D cartoon…
- `money-explainer-reels` — Make short illustrated money and economics explainer videos…
- `moneyprinter-turbo-shorts` — Guide and automate end-to-end AI short video generation…
- `mystery-documentary-skill` — Create monetization-safe, high-retention, human-touch Roman…
- `shadow-puppet-theatre` — Shadow Puppet Theatre kit — Black lace-cut puppets on rods…
- `story-shorts-3d` — Make finished vertical 9:16 animated story shorts end to end…
- `video-making-plugin` — Master launcher and overview for all 14 Genius Trading Wallah…
- `video-making` — Master launcher and menu for all 14 Genius Trading Wallah…
