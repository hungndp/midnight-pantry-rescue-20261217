#!/usr/bin/env python3
"""Midnight Pantry Rescue recipe card (make.fun entry).

Writes the final recipe text to $MAKEFUN_OUTPUT_DIR/entry.txt when that
variable is set, otherwise to /output/entry.txt. Standard library only.
"""

import os
from pathlib import Path

# The card is grouped by role so a future trim can drop or shorten one
# section without hunting through a flat blob: header, method, closing.
SECTIONS: list[tuple[str, ...]] = [
    (
        "Midnight Tuna Garlic-Chili Pasta (1 serving, 10 min)",
        "Ingredients: spaghetti 90g, water 900g, salt 9g, tuna in oil 80g drained, oil 15g, crumbs 15g, garlic 8g, chili 2g, tomato paste 15g, peas 50g, lemon 8g, fish sauce 3g, pepper 1g.",
        "Ratios: pasta:water 1:10, salt 1%, oil:crumbs 1:1; sauce = 60g pasta water, no cream.",
    ),
    (
        "1. Pasta in salted water, 1 min under packet; peas last 2 min. Reserve 120g pasta water; drain.",
        "2. Toast crumbs in 7g oil 2-3 min, golden; aside. Rest of oil: garlic+chili 30 sec, paste 90 sec, brick-red.",
        "3. Pasta+peas in pan, 60g pasta water, toss high 60-90 sec till sauce coats strands. Dry? +15g at a time.",
        "4. Off heat: tuna chunks, lemon, fish sauce, pepper; rest 30 sec; plate, top crumbs.",
    ),
    (
        "Pro tip: paste fried past raw acidity turns sweet; pasta-water starch binds oil+lemon; tuna off-heat moist, crumbs last crisp.",
        "Checks: white core = drain; garlic pale gold; sauce clings, no puddle. Swaps: beans 80g, corn, vinegar 5g.",
    ),
]


def build_text() -> str:
    """Flatten the sections into the nine-line card, one line per entry."""
    return "\n".join(line for section in SECTIONS for line in section)


def validate(text: str) -> str:
    """Enforce the competition gate and the sponsor's card range.

    Gate is 1-1000 characters; the brief asks for a 600-950 character
    card, so a text that passes the gate but misses the card range is
    still treated as a build error rather than shipped quietly.
    """
    stripped = text.strip()
    if not 1 <= len(stripped) <= 1000:
        raise ValueError(f"entry length {len(stripped)} outside gate 1-1000")
    if not 600 <= len(stripped) <= 950:
        raise ValueError(f"card length {len(stripped)} outside range 600-950")
    if len(stripped.splitlines()) != 9:
        raise ValueError("card must stay at nine lines")
    return stripped


def output_path() -> Path:
    """Resolve where the entry text belongs for this run."""
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    return out_dir / "entry.txt"


def main() -> None:
    text = validate(build_text())
    target = output_path()
    target.write_text(text + "\n", encoding="utf-8")
    # Read back what actually landed on disk: a truncated or re-encoded
    # write must fail loudly here, not at judging time.
    written = target.read_text(encoding="utf-8")
    if written != text + "\n":
        raise RuntimeError(f"read-back mismatch for {target}")


if __name__ == "__main__":
    main()
