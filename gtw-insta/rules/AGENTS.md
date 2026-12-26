# GTW · Instagram Automation & OpenReply Studio — AntiGem Rules

---

## Auto-Popup Skill Menu (Bare Plugin Invocation)

Whenever the user sends ONLY this main plugin (e.g. `/plu:gtw-insta` or `gtw-insta`) **without naming a specific skill or task**, do NOT dump long text or guess a task. **Immediately call `ask_question`** to present the skills below as 1-click popup choices (if a host limits options per call, group them by category first, then show the chosen group's skills). As soon as the user picks a skill, read its `skills/<skill>.md` (or `skills/<skill>/SKILL.md`) and start its workflow immediately.

**Available skills in `gtw-insta` (GTW · Instagram Automation & OpenReply Studio, 1 total):**
- `openreply-instagram-dm` — Configure, deploy, and customize the bundled OpenReply…
