"""Write one short late-to-work excuse for a make.fun bounty."""

import os
import sys
from pathlib import Path

TEXT = "There was a queue at the post office and I wasn't posting anything. I just wanted to be part of something."


def main() -> None:
    text = TEXT
    assert 1 <= len(text) <= 280
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    folder = Path(output_dir)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_bytes(text.encode("utf-8"))
    print(len(text), file=sys.stderr)


if __name__ == "__main__":
    main()
