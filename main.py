# SPDX-License-Identifier: MIT
"""Write the competition entry line to entry.txt deterministically."""

import os
from pathlib import Path

ENTRY = "URGENT: Everyone got kicked from the family group chat after I made my 3-year-old admin"


def output_dir() -> Path:
    override = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if override:
        return Path(override)
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        probe = primary / ".write-test"
        probe.write_text("", encoding="utf-8")
        probe.unlink()
        return primary
    except OSError:
        return Path("./output")


def main() -> None:
    target_dir = output_dir()
    target_dir.mkdir(parents=True, exist_ok=True)
    (target_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
