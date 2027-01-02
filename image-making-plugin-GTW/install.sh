#!/usr/bin/env bash
set -e
TARGET="$HOME/.gemini/config/plugins/image-making-plugin-GTW"
mkdir -p "$TARGET"
cp -r "$(dirname "$0")/"* "$TARGET/"
echo "Installed image-making-plugin-GTW"
