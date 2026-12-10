#!/usr/bin/env python3
"""Write a short original DIY recipe inspired by Baccarat Rouge 540.

The text is built from the fragrance's public notes only. It is an
inspired-by home blend, not the commercial formula.
"""

import os

LINES = [
    "BR540-inspired home blend (original, from public notes; not the commercial formula). Makes 10 ml.",
    "From perfumery suppliers (alcohol: pharmacy): saffron tincture/oil, jasmine absolute, amberwood oil, ambergris-type oil, fir balsam, cedarwood oil, ethyl maltol (sugar-cane sweetness), ambroxan, oakmoss absolute, 96% perfumer's alcohol, 10 ml amber spray, pipettes.",
    "Pre-dissolve ambroxan/ethyl maltol 10% in alcohol. Concentrate, drops (~20 = 1 ml), base first: ambroxan sol. 30, amberwood 20, ambergris-type 15, cedar 8, fir balsam 6, oakmoss 3, ethyl maltol sol. 10; heart/top last: jasmine 12, saffron 6. Swirl, rest 24 h.",
    "Dilute 2 ml concentrate + 8 ml alcohol (~20%, wearable; 1.5 ml = softer). Macerate sealed, dark/cool 2-4 weeks, shake daily week 1; sharp saffron melts into sweet, airy amber over cedar.",
    "Wear 1-2 sprays on pulse points, don't rub; patch-test first. Store upright, dark, no heat; use within a year. Too sweet? +2 drops cedar. Too sharp? +5 ambroxan sol.",
]


def build_entry() -> str:
    return "\n".join(LINES)


def main() -> None:
    text = build_entry()
    count = len(text)
    if not 1 <= count <= 1000:
        raise ValueError(f"entry must be 1-1000 characters, got {count}")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)
    print(f"[{count} characters]")


if __name__ == "__main__":
    main()
