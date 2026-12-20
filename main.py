"""Write one mom-just-learned-to-text line to entry.txt."""

import os
import sys
from pathlib import Path

TEXT = "I replied to your father. It went to the family group. Your aunt has sent a casserole."


def output_dir() -> Path:
    return Path(os.environ["MAKEFUN_OUTPUT_DIR"] if "MAKEFUN_OUTPUT_DIR" in os.environ else os.environ.get("OUTPUT_DIR", "/output"))


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    folder = output_dir()
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "entry.txt"
    path.write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
