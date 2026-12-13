"""Your Fridge Light Saw Everything at 3 A.M. — make.fun entry.

Writes one line (<=160 characters), spoken by the fridge light at 3 a.m.,
to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
"""

import os

LINE = (
    "Fridge light here: 3 a.m., cold meatloaf off the foil, mumbling "
    "'just leveling it' — at breakfast you'll blame the cat, fork marks "
    "and all; he has no thumbs."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
