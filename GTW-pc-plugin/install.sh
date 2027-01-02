#!/usr/bin/env bash
set -e
TARGET="$HOME/.gemini/config/plugins/GTW-pc-plugin"
mkdir -p "$TARGET"
cp -r "$(dirname "$0")/"* "$TARGET/"
echo "Installed GTW-pc-plugin"
