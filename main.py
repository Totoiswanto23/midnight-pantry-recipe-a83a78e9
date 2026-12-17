"""Midnight pantry recipe card: exact ratios, timed steps, one pro tip."""
import os
from pathlib import Path

ENTRY = 'SMOKY TOMATO BEANS ON GARLIC TOAST (1 serving, 12 min)\nNeed: 1 thick bread slice; 1 egg; 200g canned white beans, drained; 200g canned chopped tomatoes; 1 tbsp olive oil + 1 tsp; 1 small garlic clove, sliced; 1 tsp smoked paprika; 1/2 tsp sugar; 1 tsp vinegar; 1/4 tsp salt; pepper; chilli flakes.\n1. Medium heat: fry garlic in 1 tbsp oil 30 sec, pale gold not brown.\n2. Add paprika 5 sec, then tomatoes, beans, sugar, salt. Simmer 6-8 min, mashing 1/3 of beans, until a spoon leaves a trail.\n3. Meanwhile toast bread hard; rub with a cut garlic clove if spare.\n4. Stir in vinegar. Taste: smoky, tangy, just sweet. Spoon beans over toast.\n5. Fry egg in 1 tsp oil, medium-high, 2 min: white set, yolk runny. Put on top with pepper and chilli.\nPro tip: mashing only 1/3 makes a creamy sauce with no cream, while whole beans keep it hearty. Same 1:1 bean-to-tomato ratio works with chickpeas.\n'

def main():
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    assert 600 <= len(ENTRY) <= 1000, "recipe card must fit the length gate"
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()
