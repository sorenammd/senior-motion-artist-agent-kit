#!/usr/bin/env python3
"""Thin CLI wrapper for validating a rendered video against the 5-second contract."""
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "src"))
from motion_artist_kit.video_validator import main

if __name__ == "__main__":
    sys.exit(main())
