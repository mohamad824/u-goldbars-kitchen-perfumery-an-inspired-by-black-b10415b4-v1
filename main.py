#!/usr/bin/env python3
"""Write a Black Opium-inspired perfume formula (<=1000 chars) to /output/entry.txt."""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")

# Public inspiration notes only (not a proprietary formula).
BASE = [
    ("coffee absolute", 0.48),   # dark, bitter anchor
    ("vanilla absolute", 0.36),  # gourmand balance; coffee:vanilla = 4:3
    ("patchouli", 0.08),
    ("cedarwood", 0.08),
]
HEART = [
    ("jasmine absolute", 0.22),
    ("orange blossom", 0.22),
    ("pear", 0.16),
]
TOP = [
    ("pink pepper", 0.40),
]
CARRIER_G = 8.00
TOTAL_G = 10.00
DILUTION_PCT = 20
MACERATION_WEEKS = 4

COFFEE_G = BASE[0][1]
VANILLA_G = BASE[1][1]

TOTAL_AROMATICS_G = sum(g for _, g in BASE + HEART + TOP)


def _validate() -> None:
    assert abs(TOTAL_AROMATICS_G - 2.00) < 1e-9, TOTAL_AROMATICS_G
    assert abs(COFFEE_G / VANILLA_G - 4 / 3) < 1e-9, (COFFEE_G, VANILLA_G)
    assert 300 <= len(build_formula().encode("utf-8")) <= 1000


def build_formula() -> str:
    lines = []
    lines.append("BLACK OPIUM-INSPIRED DARK COFFEE VANILLA PARFUM — 10 g small batch")
    lines.append("Inspired by public notes (not a proprietary formula): black coffee, vanilla, jasmine, orange blossom, pear, pink pepper, patchouli, cedar.")
    lines.append("Mixing order base-heart-top. Base: " + ", ".join(f"{n} {g:.2f} g" for n, g in BASE) + ".")
    lines.append("Coffee:vanilla ratio 4:3 — coffee stays dark and bitter, vanilla rounds it into a deep gourmand rather than a cafe.")
    lines.append("Heart: " + ", ".join(f"{n} {g:.2f} g" for n, g in HEART) + ".")
    lines.append("Top: " + ", ".join(f"{n} {g:.2f} g" for n, g in TOP) + ".")
    lines.append("Total aromatics %.2f g. Dilution: %d%% perfume oil; add %.2f g carrier alcohol for %.2f g total." % (TOTAL_AROMATICS_G, DILUTION_PCT, CARRIER_G, TOTAL_G))
    lines.append("Method: weigh base, then heart, then top notes into a dark glass bottle; shake, dilute with alcohol, shake again.")
    lines.append("Maceration/cure: %d weeks in a cool dark place, shaking every few days, so coffee-bitterness and vanilla balance settle." % MACERATION_WEEKS)
    lines.append("Patch test: dilute one drop in carrier oil, apply to inner forearm, wait 24 h; stop if irritation. Avoid sun on treated skin.")
    return "\n".join(lines) + "\n"


def main() -> None:
    _validate()
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    formula = build_formula()
    encoded = formula.encode("utf-8")
    assert 300 <= len(encoded) <= 1000, f"formula length {len(encoded)} out of range"
    with open(OUTPUT_FILE, "w", encoding="utf-8") as fh:
        fh.write(formula)
    print(f"Wrote {OUTPUT_FILE} ({len(encoded)} bytes, UTF-8)")


if __name__ == "__main__":
    main()
