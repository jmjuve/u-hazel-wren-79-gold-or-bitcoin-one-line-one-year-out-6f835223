#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line of plain text to $MAKEFUN_OUTPUT_DIR/entry.txt:
a pick between gold and Bitcoin as the better store of value a year from
today, with a concrete, economically literate reason. Deterministic,
offline, no network, no secrets.
"""

import os
import sys

# Gate (competition.yaml): /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, not only white space.
MIN_CHARS = 1
MAX_CHARS = 140

# Entry, built from named parts so the pick and the reason stay explicit.
PICK = "Bitcoin"
REASON = (
    "its fixed 21M supply beats gold\u2019s mine output as real yields stay low"
)
ANGLE = "scarcity you can verify beats scarcity you can dig up"


def build_entry():
    """Assemble the single entry line from its named parts."""
    return f"{PICK}: {REASON} \u2014 {ANGLE}."


def validate(entry):
    """Enforce the gate: single non-blank line, 1-140 chars, valid UTF-8."""
    if not isinstance(entry, str):
        raise ValueError("entry must be str")
    if entry != entry.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if not (MIN_CHARS <= len(entry) <= MAX_CHARS):
        raise ValueError(
            f"entry is {len(entry)} chars, gate is {MIN_CHARS}-{MAX_CHARS}"
        )
    entry.encode("utf-8")  # must round-trip as UTF-8
    # The gate counts characters, but the file must stay a single short
    # line on disk too: cap UTF-8 bytes well under any sane line budget.
    if len(entry.encode("utf-8")) > 1024:
        raise ValueError("entry too long in UTF-8 bytes")
    # The judge's first criterion: the line must name its pick.
    if PICK not in entry:
        raise ValueError("entry must name its pick between gold and Bitcoin")
    return entry


def main():
    entry = validate(build_entry())
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(entry + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
