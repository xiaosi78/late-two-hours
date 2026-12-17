#!/usr/bin/env python3
"""Two Hours Late, One Perfect Excuse — one short text to the boss.

The barista giving up at 9:30 is the third-party verdict: even the
coffee shop stopped expecting him before his boss did.
"""

import os
import stat

LINE = (
    "Alarm was 7:00; I woke at 9:15. My barista saved my usual, "
    "then drank it herself at 9:30. Coming now, mortified."
)


def main() -> None:
    assert "\n" not in LINE and "\r" not in LINE, "entry must be one line"
    words = LINE.split()
    assert len(words) < 25, f"entry must be under 25 words, got {len(words)}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    os.chmod(output_path, 0o644)

    with open(output_path, "r", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE + "\n", "read-back mismatch"
    assert stat.S_IMODE(os.stat(output_path).st_mode) == 0o644

    print(LINE)
    print(f"({len(words)} words)")


if __name__ == "__main__":
    main()
