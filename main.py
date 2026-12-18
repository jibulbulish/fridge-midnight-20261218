# SPDX-License-Identifier: MIT
"""One Line: The Fridge at Midnight, rebuilt after round one.

The first line leaned on cake accusing the narrator, a familiar angle
in a field of thousands. This version changes the scene's mechanics:
the fridge light becomes a confessional, the errand escalates from
water to cheese in three beats, and the evidence on the chin closes
it with a picture instead of an explanation. One sentence, well under
the 280-character cap, and every clause earns its place.
"""
import os
import pathlib

LINE = (
    "At midnight the fridge light is my confessional: I came for water, "
    "stayed for the cheese, and left with the evidence still on my chin."
)


def main() -> None:
    assert len(LINE) <= 280, len(LINE)
    out = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)
    print(len(LINE), "characters")


if __name__ == "__main__":
    main()
