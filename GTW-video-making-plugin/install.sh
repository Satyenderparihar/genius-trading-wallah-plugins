#!/usr/bin/env bash
set -e
TARGET="$HOME/.gemini/config/plugins/GTW-video-making-plugin"
mkdir -p "$TARGET"
cp -r "$(dirname "$0")/"* "$TARGET/"
echo "Installed GTW-video-making-plugin"
