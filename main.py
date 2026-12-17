#!/usr/bin/env python3
"""Write one midnight pantry rescue recipe card to /output/entry.txt."""

import os

TEXT = """Midnight Garlic-Peanut Chili Noodles (1 hungry human, 12 minutes)
You need: 100g spaghetti or instant noodles; 2 tbsp peanut butter; 1 tbsp soy sauce; 2 tsp vinegar; 1 tsp sugar; 2 garlic cloves, minced; 1 tsp chili flakes; 3 tbsp neutral oil; a pinch of salt.
1. Boil noodles in salted water until just shy of done; save 120ml of the pasta water.
2. In your eating bowl, whisk peanut butter, soy, vinegar and sugar with 60ml hot pasta water until pourable.
3. Heat the oil until shimmering, take it off the heat, add garlic and chili flakes for 30 seconds — fragrant, not brown.
4. Toss noodles through the sauce, splashing in pasta water until glossy and clinging; pour the garlic-chili oil over and toss again. Taste: vinegar for brightness, soy for salt.
Pro tip: sauce first, noodles second — hot starchy water turns peanut butter silky instead of clumpy, and vinegar added last stays bright, not harsh."""


def main() -> None:
    # Gate guard: UTF-8 text, 1-1000 characters, never blank.
    assert TEXT.strip()
    assert 1 <= len(TEXT) <= 1000, f"text is {len(TEXT)} chars, cap is 1000"
    path = "/output/entry.txt" if os.path.isdir("/output") else "entry.txt"
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(TEXT + "\n")
    print(TEXT)


if __name__ == "__main__":
    main()
