#!/usr/bin/env python3
"""Write a short iced matcha latte recipe, measured in grams."""
import os
import re
from pathlib import Path

RECIPE = """Iced Matcha Latte (one 350 g glass)
4 g ceremonial matcha, 60 g water at 75°C, 12 g honey or sugar syrup, 180 g cold milk, 90 g ice.
Whisk matcha with the water in a brisk W motion for 20 seconds, until glossy with fine foam.
Fill the glass with ice, add syrup and milk, then pour the matcha slowly over the back of a spoon so it layers on top.
Tip: keep the water under 80°C at a 1:15 matcha-to-water ratio — hotter or stronger turns sweet, grassy matcha bitter."""


def validate(text: str) -> None:
    for needed in ("matcha", "water", "milk", "Whisk", "spoon", "layers", "Tip:", "80°C", "1:15"):
        assert needed in text, f"missing {needed!r}"
    grams = re.findall(r"\d+ g\b", text)
    assert len(grams) >= 6, f"expected gram amounts, got {grams}"
    assert len(text.split()) <= 110, "recipe should stay short"
    # Ratio sanity: 4 g matcha in 60 g water really is 1:15.
    assert 60 / 4 == 15 and "4 g ceremonial matcha, 60 g water" in text


def main() -> None:
    validate(RECIPE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(RECIPE + "\n", encoding="utf-8")
    print(f"{len(RECIPE.split())} words, {len(RECIPE)} chars")
    print(RECIPE)


if __name__ == "__main__":
    main()
