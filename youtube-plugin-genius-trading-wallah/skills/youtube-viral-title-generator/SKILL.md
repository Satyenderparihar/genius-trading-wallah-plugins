---
name: youtube-viral-title-generator
description: Generates 10 high-CTR YouTube titles using curiosity gaps, power words, and proven viral formulas for any video topic. Use whenever the user asks for "YouTube titles", "viral title ideas", or "CTR title banao".
---

# YouTube Viral Title Generator

Crafts click-worthy, algorithm-friendly YouTube titles (under 60 characters where possible) without clickbait disappointment.

## Execution Workflow
1. Take the user's video topic, target language (Hindi, Hinglish, English), and niche.
2. Generate **10 distinct titles** across 5 proven angles:
   - 2 Curiosity Gap titles
   - 2 Number / Listicle titles
   - 2 Contrarian / Shock titles
   - 2 Story / Documentary titles
   - 2 Search / SEO-optimized titles
3. Highlight the **#1 Top Recommended Title** + matching 3-word Thumbnail Text.

## Example Prompts
- `"Give me 10 viral YouTube titles for a video on AI Agents"`
- `"इस topic के लिए high-CTR Hinglish YouTube titles बनाओ"`

## Usage Examples (English & Hindi)
- **English:** "Run youtube viral title generator for me"
- **Hindi / Hinglish:** "Mere liye youtube viral title generator chalao"

## Live YouTube Channel Browser Fallback
Whenever the user shares a YouTube channel URL (e.g., `https://www.youtube.com/@handle/videos`) and `search_web` only returns the main channel link without individual video titles/views:
- Offer or invoke the `browser` subagent (`Model: "flash"`) to open the live `/videos` page, read the channel's exact recent video titles and view counts, identify what title patterns get the highest views, and generate 10 high-CTR titles tailored to that channel's proven winners.
