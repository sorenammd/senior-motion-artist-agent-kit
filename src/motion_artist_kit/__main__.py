"""Module entrypoint for `python -m motion_artist_kit`."""
import sys

from .cli import main

if __name__ == "__main__":
    sys.exit(main())
