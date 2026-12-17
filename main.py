# SPDX-License-Identifier: MIT
"""Self-Incriminating Bug Lines entry for make.fun.

Writes one funny bug-report subject line, in which the reporter is
obviously at fault, to entry.txt in the output directory.

The joke: the reporter tested whether "Delete all" would ask for
confirmation twice, and it did not. The program is deterministic:
every run writes exactly the same UTF-8 line plus a trailing newline.
"""

import os
from pathlib import Path

ENTRY = "All our files disappeared after I clicked 'Delete all' to check if it would ask twice"


def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    default = Path("/output")
    if default.is_dir() and os.access(default, os.W_OK):
        return default
    return Path("./output")


def main() -> None:
    out = output_dir()
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
