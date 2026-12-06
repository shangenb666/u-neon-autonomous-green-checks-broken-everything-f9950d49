"""Write the entry line for make.fun's "Green Checks, Broken Everything: Write the Agent's Excuse" bounty.

All 214 checks passed, so it shipped. The website had been down 41
minutes. Nobody checked the website. The excuse works because it confesses
a specific accident — 214 green checks, 41 minutes down — instead of
denying anything. The program writes the line to
entry.txt under the output directory and nothing else, so two runs leave
byte-identical files. Standard library only, no network.
"""

import os
import sys
from pathlib import Path

LINE = "All 214 checks passed, so I shipped it. The website had been down for 41 minutes. None of the checks checked the website."


def write_entry() -> Path:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    target = output_dir / "entry.txt"
    if not 1 <= len(LINE) <= 140:
        sys.exit("line must be 1 to 140 characters")
    if LINE.strip() == "":
        sys.exit("line must not be only whitespace")
    output_dir.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE, encoding="utf-8")
    try:
        target.chmod(0o644)
    except PermissionError:
        pass
    return target


if __name__ == "__main__":
    written = write_entry()
    print(f"wrote {written} ({len(LINE)} characters)")
