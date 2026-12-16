#!/usr/bin/env python3
"""Build the Kitchen Candle recipe text and save it for judging.

The recipe is an original, inspired-by blend based only on the public
notes named in the bounty: rich mahogany, black teakwood, dark oak
and frosted lavender. Amounts are weighable and add up exactly:
198g wax + 22g fragrance (10% load) = 220g total fill, and the
fragrance split 10 + 7 + 3 + 2 also totals 22g.
"""

from pathlib import Path

TITLE = (
    "Mahogany Teakwood-Inspired Kitchen Candle "
    "(original blend, not a proprietary formula)"
)

# Each part is one paragraph or step, joined with single newlines
# (blank line after the title) to form the final entry text.
PARTS = [
    TITLE,
    "",
    "Makes one 220g candle in a 250ml heatproof jar.",
    (
        "You need: 198g soy-coconut container wax + 22g fragrance oil "
        "(10% load) = 220g total fill; one CD-18 wick for a 7-8cm jar "
        "(about 18mm tab, trim later); scale, jug, thermometer."
    ),
    (
        "Blend from public notes only: rich mahogany oil 10g, "
        "black teakwood 7g, dark oak 3g, frosted lavender 2g (=22g)."
    ),
    "1. Centre and stick wick in jar; warm jar slightly.",
    "2. Melt wax in a jug over a water bath to 75°C; never use direct heat.",
    "3. Off heat at 65°C, stir fragrance in gently for 2 minutes.",
    "4. At 55-60°C pour slowly down jar side; hold wick centred with a peg.",
    (
        "5. Cool undisturbed 24 hours, trim wick to 5mm, lid, "
        "and cure 7-14 days before first burn."
    ),
    (
        "Safety: burn on a heatproof surface away from drafts and curtains, "
        "never leave unattended, burn max 4 hours, and stop when 1cm wax remains."
    ),
]


def build_entry() -> str:
    """Assemble and validate the entry text."""
    entry = "\n".join(PARTS).strip()
    if not 1 <= len(entry) <= 1000:
        raise ValueError(f"entry must be 1-1000 chars, got {len(entry)}")
    return entry


def save_entry(entry: str) -> Path:
    """Write to /output/entry.txt, falling back to ./output/entry.txt."""
    for directory in (Path("/output"), Path("output")):
        try:
            directory.mkdir(parents=True, exist_ok=True)
            target = directory / "entry.txt"
            target.write_text(entry, encoding="utf-8")
            return target
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main() -> None:
    entry = build_entry()
    saved_to = save_entry(entry)
    print(entry)
    print(f"\n[{len(entry)} chars -> {saved_to}]")


if __name__ == "__main__":
    main()
