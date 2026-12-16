import os
from pathlib import Path

PLAN_LINES = [
    "1. Boil a kettle. Ladle 1 litre of broth, a third, from the 3-litre pot into a heatproof jug; keep it to season tomorrow's cooking.",
    "2. Stir in 600ml hot water, 1 small potato and 1 carrot, both cut in 5mm dice.",
    "3. Simmer 7 minutes; add 150g frozen peas and simmer 3 more minutes, until the potato is tender. Stir in 1 tablespoon lemon juice and 1 teaspoon sugar.",
    "4. Taste a cooled spoonful. Still harsh? Swap 500ml broth for 500ml hot water, simmer 2 minutes, then serve with plain bread.",
    "Why it works: removing a third of the salty broth, then diluting with unsalted food, cuts the salt in every spoonful.",
]


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    text = "\n".join(PLAN_LINES)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
