#!/usr/bin/env bash
set -e
TARGET="$HOME/.gemini/config/plugins/all-plugin-GTW"
echo "Installing all-plugin-GTW to $TARGET..."
mkdir -p "$TARGET"
cp -r "$(cd "$(dirname "$0")" && pwd)/"* "$TARGET/"
echo "Done! Plugin installed successfully."
