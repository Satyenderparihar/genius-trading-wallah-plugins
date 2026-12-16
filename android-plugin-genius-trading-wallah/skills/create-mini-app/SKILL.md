---
name: create-mini-app
description: Turns any 1-line idea (e.g., "EMI Calculator", "Habit Tracker", "Pomodoro Timer", "Unit Converter", "Expense Splitter") into a polished, interactive, single-file HTML/CSS/JS mini-app that runs live inside the AntiGem chat using ```html_app. Use whenever the user asks to "make a mini app", "build a quick tool", "calculator banao", or wants an instant interactive UI in chat.
---

# Instant Mini-App (Prompt-to-App)

Turn any 1-line user idea into a modern, responsive, interactive mini-app rendered directly inside the chat via an `html_app` code block.

## Step 1: Understand the Idea
Identify from the user's prompt:
- **Core Purpose**: What the app does (e.g., calculator, tracker, timer, converter, quiz, dashboard).
- **Inputs & Outputs**: What the user enters/clicks and what updates live.
- **Persistence**: Use `localStorage` if the app tracks state (e.g., tasks, habits, expenses) so data persists across reloads.

## Step 2: Build a Self-Contained `html_app`
Output a single ```html_app code block containing:
1. **Clean, Modern UI**:
   - Dark/light friendly styling with CSS variables, smooth transitions, rounded cards, and clear typography.
   - Mobile & desktop responsive layout.
2. **Zero External Build Steps**:
   - Inline `<style>` and `<script>` inside one HTML document.
   - CDN libraries (e.g., Chart.js, Lucide icons) are allowed if helpful, but keep it fast and lightweight.
3. **Sandbox-Safe JavaScript**:
   - **NEVER** use `alert()`, `confirm()`, or `prompt()`, or `window.open()` (blocked in sandbox). Use inline toast messages or custom modal dialogs instead.
   - Use `localStorage` for saving user state when applicable.

## Step 3: Present to User
- Render the ```html_app block directly in the response so it launches immediately in chat.
- Briefly explain in 2-3 bullet points (in Devanagari Hindi + English technical terms) how to use it.

## Usage Examples (English & Hindi)
- **English:** "Run create mini app for me"
- **Hindi / Hinglish:** "Mere liye create mini app chalao"
