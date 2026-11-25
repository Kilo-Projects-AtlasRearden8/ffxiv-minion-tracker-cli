"""Allow ``python -m ffxiv_minion_tracker``."""

import sys

from .cli import main

if __name__ == "__main__":
    sys.exit(main())
