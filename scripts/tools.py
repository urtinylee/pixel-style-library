#!/usr/bin/env python3
"""Dispatch pinned offline tools without shell interpolation."""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TARGETS = {
    'studio': ROOT / 'vendor/studio/scripts/pixel_art.py',
    'forge': ROOT / 'vendor/forge/scripts/pixel_studio.py',
}
if __name__ == '__main__':
    if len(sys.argv) < 2 or sys.argv[1] not in TARGETS:
        print('Usage: tools.py {studio|forge} [upstream arguments]', file=sys.stderr)
        sys.exit(2)
    sys.exit(subprocess.call([sys.executable, str(TARGETS[sys.argv[1]]), *sys.argv[2:]]))
