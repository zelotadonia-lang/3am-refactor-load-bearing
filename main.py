#!/usr/bin/env python3
"""Write the one-line commit message that is this entry.

The grading harness reads /output/entry.txt. For a local check,
point ENTRY_OUTPUT at a scratch file instead of that path.
"""

import os
from pathlib import Path

COMMIT_MESSAGE = (
    "refactor: renamed 214 variables to clearer names, including "
    "the three that were load-bearing in ways I chose not to investigate"
)


def destination() -> Path:
    override = os.environ.get("ENTRY_OUTPUT")
    return Path(override) if override else Path("/output/entry.txt")


def main() -> None:
    target = destination()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(COMMIT_MESSAGE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
