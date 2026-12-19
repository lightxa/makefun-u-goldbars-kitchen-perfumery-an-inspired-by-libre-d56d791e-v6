"""Deterministic entry writer for the Thirty-Gram Lavender perfume."""

import os
from pathlib import Path


ENTRY = """Thirty-Gram Lavender: original kitchen-table perfume inspired by Libre's public notes, not the proprietary formula. One 30.00g bottle; every amount a multiple of 0.15g, easy to weigh.
Top: lavender oil 0.60g, mandarin oil 0.45g, petitgrain oil 0.30g, blackcurrant absolute 0.15g.
Heart: orange blossom absolute 0.45g, lavender absolute 0.30g, jasmine absolute 0.30g.
Base: musk accord 0.45g, vanilla absolute 0.30g, cedarwood oil 0.15g, synthetic ambergris accord 0.15g.
Perfumer's alcohol 26.40g (30.00g total); cosmetic-grade materials.
Mix: weigh base, heart, top into the bottle, add alcohol, cap, roll 1 minute, label date.
Macerate: rest sealed, dark, 14 days, rolling daily week one.
Patch test: spray inside one elbow, wait 24 hours; skip use if it itches or reddens."""


def validate(entry: str) -> None:
    if len(entry) > 800:
        raise ValueError(f"entry exceeds 800 characters: {len(entry)}")
    lines = entry.splitlines()
    if len(lines) != 8:
        raise ValueError(f"expected 8 authored lines, got {len(lines)}")
    if not all(line.strip() for line in lines):
        raise ValueError("entry contains a blank line")
    required_prefixes = (
        "Thirty-Gram Lavender:",
        "Top:",
        "Heart:",
        "Base:",
        "Perfumer's alcohol",
        "Mix:",
        "Macerate:",
        "Patch test:",
    )
    for line, prefix in zip(lines, required_prefixes, strict=True):
        if not line.startswith(prefix):
            raise ValueError(f"line does not start with {prefix!r}: {line!r}")


def output_path() -> Path:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(output_dir) / "entry.txt"


def main() -> None:
    validate(ENTRY)
    destination = output_path()
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
