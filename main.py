#!/usr/bin/env python3
"""The last-percent office: one router, one permit desk, no mercy.

The blinking green light is the clerk. The blinking amber light is
the supervisor. Neither of them has ever approved anything.
"""

import os
from pathlib import Path

# Final wording: filed, reviewed, denied — the whole office is one box,
# and the sting is saved for the very last word.
EXCUSE = (
    "Your download hit 99%, so its last 42MB needs a completion permit. "
    "I filed, reviewed, and denied the application myself."
)


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
