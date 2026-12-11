#!/usr/bin/env python3
"""Write one DIY recipe text to /output/entry.txt (make.fun program/v1 gate)."""

from pathlib import Path

RECIPE = """Sauvage at Home — original inspired-by DIY (10 mL)

Note architecture:
Top: Calabrian bergamot (bright citrus opening).
Heart: Sichuan pepper + lavender + star anise (peppered aromatic spice).
Base: ambroxan + vanilla (mineral amber dry-down, soft sweet finish).

Formula (drops ≈ 0.05 mL)
Calabrian bergamot 12
Sichuan pepper 3
Lavender 5
Star anise 1
Ambroxan 10% in ethanol 8 (=0.04 g ambroxan)
Vanilla absolute 10% 4

Mixing order
1) Ambroxan + vanilla first; swirl 20 s.
2) Heart oils (pepper, lavender, star anise); swirl 20 s.
3) Bergamot last; swirl gently 10 s.

Maceration & dilution
Rest concentrate 48 h sealed. Dilute with 9 mL perfumer's ethanol (or 95% vodka) to ~12% final concentration. Cap and macerate 2 weeks, shake 30 s daily.

Safety
Patch test 24 h before wear. Ethanol is flammable — no flames or heat. Mix with good ventilation. Store sealed, cool, dark, away from children.
"""

OUT = Path("/output/entry.txt")


REQUIRED_NOTES = (
    "Calabrian bergamot",
    "Sichuan pepper",
    "lavender",
    "star anise",
    "ambroxan",
    "vanilla",
)


def main() -> None:
    text = RECIPE
    if not text.strip():
        raise SystemExit("entry is empty")
    if not (1 <= len(text) <= 1000):
        raise SystemExit(f"entry length {len(text)} outside gate 1..1000")
    lowered = text.lower()
    for note in REQUIRED_NOTES:
        if note.lower() not in lowered:
            raise SystemExit(f"missing required note: {note}")
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(text, encoding="utf-8")
    print(f"wrote {OUT} ({len(text)} chars)")


if __name__ == "__main__":
    main()
