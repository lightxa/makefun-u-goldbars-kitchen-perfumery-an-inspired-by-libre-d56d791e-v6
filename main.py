#!/usr/bin/env python3
"""Write the Thirty-Gram Lavender perfume recipe entry."""
import os
from pathlib import Path

LINES = [
    "Thirty-Gram Lavender: original kitchen-table perfume inspired by Libre's public notes, not the proprietary formula. One 30.00g bottle; every amount a multiple of 0.15g, easy to weigh.",
    "Top: lavender oil 0.60g, mandarin oil 0.45g, petitgrain oil 0.30g, blackcurrant absolute 0.15g.",
    "Heart: orange blossom absolute 0.45g, lavender absolute 0.30g, jasmine absolute 0.30g.",
    "Base: musk accord 0.45g, vanilla absolute 0.30g, cedarwood oil 0.15g, synthetic ambergris accord 0.15g.",
    "Perfumer's alcohol 26.40g (30.00g total); cosmetic-grade materials.",
    "Mix: weigh base, heart, top into the bottle, add alcohol, cap, roll 1 minute, label date.",
    "Macerate: rest sealed, dark, 14 days, rolling daily week one.",
    "Patch test: spray inside one elbow, wait 24 hours; skip use if it itches or reddens.",
]
MAX_CHARS = 800
ENCODING = "utf-8"


def build_entry() -> str:
    """Join the recipe lines into the final entry text."""
    return "\n".join(LINES)


def validate(text: str) -> str:
    """Check length and the patch test note before writing."""
    if len(text) > MAX_CHARS:
        raise ValueError("entry exceeds the character limit")
    if "Patch test" not in text:
        raise ValueError("entry needs a patch test note")
    return text


def output_path() -> Path:
    """Resolve the entry file from the environment or the default."""
    return Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"


def main() -> None:
    """Write the validated recipe to the output file."""
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(validate(build_entry()) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
