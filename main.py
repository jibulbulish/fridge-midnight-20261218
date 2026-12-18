# SPDX-License-Identifier: MIT
"""One Line: The Fridge at Midnight — writes the entry line to entry.txt."""
import os
import pathlib

# The joke: the fridge light is the only honest witness, and it has seen this
# exact "just water" performance every night this week.
LINE = (
    "I opened the fridge for water and the leftover cake looked at me like, "
    "\u201cWe both know why you\u2019re really here, and it isn\u2019t hydration.\u201d"
)


def main() -> None:
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    assert 1 <= len(LINE) <= 280, "one-liner gate: 1-280 characters"
    print(f"fridge line written ({len(LINE)} chars)")


if __name__ == "__main__":
    main()
