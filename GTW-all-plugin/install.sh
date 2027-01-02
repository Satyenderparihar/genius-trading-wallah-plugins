#!/usr/bin/env bash
set -e
TARGET="$HOME/.gemini/config/plugins/GTW-all-plugin"
echo "Installing GTW-all-plugin to $TARGET..."
mkdir -p "$TARGET"
cp -r "$(cd "$(dirname "$0")" && pwd)/"* "$TARGET/"
echo "Done! Plugin installed successfully."
