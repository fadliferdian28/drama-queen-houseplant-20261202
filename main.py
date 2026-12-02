"""Drama Queen Houseplant — one line in the voice of a neglected houseplant.

Writes the entry to $MAKEFUN_OUTPUT_DIR/entry.txt (default "/output").
Stdlib only, deterministic, no network, no environment secrets.
"""

import os
from pathlib import Path

ENTRY = "You water the plastic fern more than me, and it does not even have the decency to die."

# Gate from the competition rules: entry.txt must be 1-140 chars.
MAX_CHARS = 140


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    dest = output_dir / "entry.txt"
    dest.write_text(ENTRY, encoding="utf-8")
    # Read-back verification: the file must hold exactly the entry,
    # 1-140 chars, and nothing but whitespace is not allowed.
    written = dest.read_text(encoding="utf-8")
    assert written == ENTRY, "entry.txt does not match the entry"
    assert 1 <= len(written) <= MAX_CHARS, "entry out of the 1-140 char gate"
    assert written.strip(), "entry is only whitespace"


if __name__ == "__main__":
    main()
