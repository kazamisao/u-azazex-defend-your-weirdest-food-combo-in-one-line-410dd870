"""Defend Your Weirdest Food Combo in One Line - entry.

Writes a single line defending an unlikely pairing - cold peaches
drowned in hot black coffee - to $MAKEFUN_OUTPUT_DIR/entry.txt.
"""

import os

LINE = (
    "Cold sliced peaches drowned in hot black coffee stay firm while "
    "the heat blooms their perfume, so breakfast tastes like cobbler "
    "that finally learned to wake you up."
)


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise ValueError(f"LINE length out of range: {len(LINE)}")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
