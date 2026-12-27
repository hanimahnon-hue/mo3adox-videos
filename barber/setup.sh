#!/bin/bash
# deps, free voice, caption font
set -e
cd "$(dirname "$0")/.."
bash setup.sh
pip install --break-system-packages -q cairocffi opencv-python-headless
fc-list | grep -q "Anton" || { mkdir -p ~/.fonts; cp tools/geo/fonts/Anton-Regular.ttf ~/.fonts/; fc-cache -f; }
echo barber setup ok
