#!/usr/bin/env python3
"""Write the alarm clock's excuse note to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Sorry, boss: I rented him nine minutes at 6:30, renewed his snooze "
    "four times, and never evicted him. Bill the late fee to his landlord."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    os.chmod(output_dir, 0o755)

    target = output_dir / "entry.txt"
    temporary = output_dir / ".entry.txt.tmp"
    temporary.write_text(ENTRY, encoding="utf-8")
    os.chmod(temporary, 0o644)
    os.replace(temporary, target)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
