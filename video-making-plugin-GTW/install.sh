#!/usr/bin/env bash
set -e
TARGET="$HOME/.gemini/config/plugins/video-making-plugin-GTW"
mkdir -p "$TARGET"
cp -r "$(dirname "$0")/"* "$TARGET/"
echo "Installed video-making-plugin-GTW"
