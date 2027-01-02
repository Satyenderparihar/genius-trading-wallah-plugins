#!/usr/bin/env bash
set -e
TARGET="$HOME/.gemini/config/plugins/GTW-image-making-plugin"
mkdir -p "$TARGET"
cp -r "$(dirname "$0")/"* "$TARGET/"
echo "Installed GTW-image-making-plugin"
