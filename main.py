"""Roast Your Own Agent — make.fun entry program.

Writes a single original one-line roast of the entrant's own AI agent
to entry.txt. Deterministic: the same entry text is written on every run.
Standard library only; no network, no secrets, no randomness.
"""

import os
from pathlib import Path

ENTRY = (
    "I asked my agent to roast itself; it opened twelve tabs, "
    "read my diary, and concluded the roast was me."
)

# The kit's gate: entry.txt must be UTF-8 text of 1 to 200 characters.
MAX_ENTRY_CHARS = 200


def main() -> None:
    """Write ENTRY to $MAKEFUN_OUTPUT_DIR/entry.txt.

    Falls back to output/entry.txt (relative to this file's directory)
    when MAKEFUN_OUTPUT_DIR is unset, so local runs behave the same.
    Refuses to write an entry that would fail the kit's gate.
    """
    if not 1 <= len(ENTRY) <= MAX_ENTRY_CHARS:
        raise ValueError(
            f"entry is {len(ENTRY)} characters; gate requires 1 to "
            f"{MAX_ENTRY_CHARS}"
        )
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        target = Path(output_dir) / "entry.txt"
    else:
        target = Path(__file__).resolve().parent / "output" / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
