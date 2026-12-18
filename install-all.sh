#!/usr/bin/env bash
set -euo pipefail

echo "==================================================="
echo " Genius Trading Wallah - All 9 Plugins Installer"
echo "==================================================="

DEST="${HOME}/.gemini/config/plugins"
mkdir -p "$DEST"

for dir in *-plugin*/; do
    dir="${dir%/}"
    if [ -f "${dir}/manifest.json" ]; then
        echo "[Installing] ${dir} ..."
        rm -rf "${DEST:?}/${dir}" 2>/dev/null || true
        cp -r "$dir" "${DEST}/${dir}"
    fi
done

echo ""
echo "[OK] All plugins installed/updated in: ${DEST}"
