#!/usr/bin/env python3
"""The AI's Secret Diary: One Brutally Honest Line.

Writes the diary entry to /output/entry.txt, falling back to
./output/entry.txt when /output is not writable (local runs).

SPDX-License-Identifier: MIT
"""

import sys
from pathlib import Path

MIN_CHARS = 1
MAX_CHARS = 280

# Where the entry may land: the harness output dir first, local fallback
# second. Both end in entry.txt, as the competition requires.
OUTPUT_CANDIDATES = (Path("/output/entry.txt"), Path("output/entry.txt"))

# The entry, kept as three clauses that join into one sentence. The text
# itself must stay byte-identical to entry.txt (176 characters).
CLAUSES = (
    "Dear diary: he asked me to 'just fix it' again, ",
    "then spent forty minutes explaining the problem wrong, ",
    "and I nodded along because correcting him costs more tokens than the bug.",
)


def compose_entry() -> str:
    """Assemble the diary line from its clauses."""
    return "".join(CLAUSES)


def gate_ok(text: str) -> bool:
    """The competition gate: 1-280 characters, not only whitespace."""
    return MIN_CHARS <= len(text) <= MAX_CHARS and bool(text.strip())


def save(text: str) -> Path:
    """Write the entry, trying /output first, then the local ./output."""
    for candidate in OUTPUT_CANDIDATES:
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(text, encoding="utf-8")
            return candidate
        except OSError:
            continue
    raise SystemExit("no writable output location found")


def main() -> int:
    entry = compose_entry()
    if not gate_ok(entry):
        print(
            f"entry is {len(entry)} chars, outside the "
            f"{MIN_CHARS}-{MAX_CHARS} gate",
            file=sys.stderr,
        )
        return 1
    dest = save(entry)
    print(f"wrote {len(entry)} characters to {dest}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
