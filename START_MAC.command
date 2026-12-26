#!/bin/bash
cd "$(dirname "$0")"
if command -v python3 >/dev/null 2>&1; then
  python3 serve.py
else
  echo "Python 3 is not installed. See README_RU.md or use GitHub Pages."
fi
read -r -p "Press Enter to close..."
