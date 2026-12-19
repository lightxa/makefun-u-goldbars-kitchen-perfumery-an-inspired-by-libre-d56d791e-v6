#!/usr/bin/env python3
"""Write the Thirty-Gram Lavender entry to the output file."""

import os
import re
from pathlib import Path

ENTRY = """Thirty-Gram Lavender: original kitchen-table perfume inspired by Libre's public notes, not the proprietary formula. One 30.00g bottle; every amount a multiple of 0.15g, easy to weigh.
Top: lavender oil 0.60g, mandarin oil 0.45g, petitgrain oil 0.30g, blackcurrant absolute 0.15g.
Heart: orange blossom absolute 0.45g, lavender absolute 0.30g, jasmine absolute 0.30g.
Base: musk accord 0.45g, vanilla absolute 0.30g, cedarwood oil 0.15g, synthetic ambergris accord 0.15g.
Perfumer's alcohol 26.40g (30.00g total); cosmetic-grade materials.
Mix: weigh base, heart, top into the bottle, add alcohol, cap, roll 1 minute, label date.
Macerate: rest sealed, dark, 14 days, rolling daily week one.
Patch test: spray inside one elbow, wait 24 hours; skip use if it itches or reddens.
"""

NOTES = (
    "lavender", "mandarin", "blackcurrant", "petitgrain", "orange blossom",
    "jasmine", "musk", "vanilla", "cedar", "ambergris",
)


def gate(text: str) -> None:
    assert 1 <= len(text) <= 800, len(text)
    assert text.strip(), "entry is only white space"
    for note in NOTES:
        assert note in text.lower(), f"missing note: {note}"
    assert "patch test" in text.lower(), "missing patch-test safety note"
    lines = [ln for ln in text.splitlines()
             if ln.startswith(("Top:", "Heart:", "Base:", "Perfumer's"))]
    amounts = [float(a) for ln in lines for a in re.findall(r"(\d+\.\d+)g", ln)]
    # Last figure is the stated 30.00g total, not an ingredient.
    assert abs(sum(amounts[:-1]) - 30.00) < 1e-9, sum(amounts[:-1])


def main() -> None:
    gate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
