# Genius Trading Wallah — Mini Web Tool Generator Plugin Rules

1. **Single-File & Offline-First**: Always generate a self-contained `.html` file with inline CSS and vanilla JavaScript (zero external CDN dependencies) so it runs offline on Android mobile and desktop browsers.
2. **Mobile-First UI**: Ensure responsive layout, touch-friendly controls, and dark/light mode compatibility.
3. **No Blocking Popups**: Never use `alert()`, `confirm()`, or `prompt()`; render all validation and feedback inline.
4. **Clean Storage**: On Windows, store generated tools inside `D:\Antigravity\`; on Android/Termux, store inside `~/Antigravity/` or the active workspace.

## Cross-Plugin Handoff
- When a task needs thumbnails, route to image-making-plugin or canva-plugin.
- When a task needs Shorts/Reels scripts, route to youtube-plugin.
