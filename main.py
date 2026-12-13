"""Taste of Home: One Line, One Trick — entry program.

Writes one home recipe line (at most 200 characters) to /output/entry.txt.
The line names a dish and the single trick that makes it taste like home:
chilling the boiled pork belly so it shaves thin and crisps at the edges.
"""

import os

LINE = (
    "Mum's twice-cooked pork: chill the boiled belly 20 minutes, shave it "
    "thin, fry till the edges curl crisp and glossy in chili oil — Dad "
    "'tastes for salt' until half the garlic sprouts vanish."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise ValueError(f"entry line is {len(LINE)} characters, cap is 200")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
