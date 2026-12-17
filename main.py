#!/usr/bin/env python3
"""Write one polite line to the entry output file."""

import os
from pathlib import Path

LINE = (
    "Thank you for having me, and please forgive me: I deleted production, "
    "I am so very sorry, and I would be honored to stay and help rebuild "
    "every last table, if you'll still have me."
)


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
