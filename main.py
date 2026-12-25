"""Write the Santal-inspired formula entry to entry.txt.

One concise DIY fragrance formula: top, heart and base notes in grams
that sum exactly, a dilution ratio, mixing and maceration steps, and a
patch-test safety note. Standard library only, deterministic, offline.
Every material is named as a single weighable ingredient; the two
prediluted materials state their strength so nothing is left to guess.
"""

import os
import stat
from decimal import Decimal

# Concentrate, grams per 100 g finished parfum at 20%.
BASE = [
    ("sandalwood oil", Decimal("7.00")),
    ("Sandalore", Decimal("2.00")),
    ("Javanol", Decimal("0.20")),
    ("Iso E Super", Decimal("2.40")),
    ("Virginia cedarwood oil", Decimal("1.60")),
    ("ambroxan", Decimal("0.80")),
    ("ethylene brassylate", Decimal("1.20")),
    ("labdanum absolute (pourable)", Decimal("0.40")),
    ("cypriol (papyrus) oil", Decimal("0.40")),
    ("rectified birch tar 10% in DPG", Decimal("0.20")),
]
HEART = [
    ("alpha-isomethyl ionone (iris-violet powder)", Decimal("1.60")),
    ("Hedione", Decimal("1.20")),
]
TOP = [
    ("green cardamom oil", Decimal("0.60")),
    ("violet leaf absolute 10% in DPG", Decimal("0.40")),
]
ALCOHOL = Decimal("80.00")


def layer(name, items):
    parts = ", ".join(f"{label} {grams:.2f} g" for label, grams in items)
    return f"{name}: {parts}."


def build_entry():
    concentrate = sum(g for _, g in BASE + HEART + TOP)
    assert concentrate == Decimal("20.00"), concentrate
    assert concentrate + ALCOHOL == Decimal("100.00")
    lines = [
        "Santal-inspired parfum, 100 g at 20%: 20.00 g concentrate "
        "+ 80.00 g perfumer's alcohol.",
        layer("Base", BASE),
        layer("Heart", HEART),
        layer("Top", TOP) + " Concentrate sums to 20.00 g.",
        "Dissolve ambroxan in the alcohol in a 40C water bath; weigh "
        "the rest base to top into amber glass, add that alcohol, stir "
        "clear. Seal, macerate 4 weeks cool/dark, shake daily week one, "
        "chill 48 h, paper-filter, rest 7 days.",
        "Check every material against supplier/IFRA Category 4 limits "
        "first (birch tar, violet leaf, cardamom especially). Patch-test "
        "finished spray inside elbow 24 h; wash off and stop if "
        "irritated. Flammable, keep from eyes and children.",
    ]
    return "\n".join(lines)


ENTRY = build_entry()


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    os.chmod(path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)
    with open(path, encoding="utf-8") as handle:
        assert handle.read() == ENTRY


if __name__ == "__main__":
    main()
