"""Save the Oversalted Soup: double-batch rescue plan.

Writes the rescue plan to /output/entry.txt. Standard library only.
"""

import os

PLAN = """Double it, don't drain it.
1. Tip the soup into a big pot, at least 4 litres. Add 1.5 litres kettle-boiled water and 200 g rinsed split red lentils.
2. Simmer 12 minutes, stirring twice; split lentils soften fast and thicken it. Stir in 300 g frozen peas for the last 3 minutes.
3. Taste. Still salty? Add 250 ml hot water and simmer 2 minutes more.
4. Stir in 1 tablespoon lemon juice, 1 tablespoon olive oil and chopped herbs; rest 1 minute.
5. Serve now; cool the extra and freeze it in portions.
Why: doubling the unsalted volume roughly halves the salt in every spoonful, lentils restore the body, and the freezer means nothing is wasted.
"""


def main():
    words = len(PLAN.split())
    chars = len(PLAN)
    assert words <= 120, words
    assert chars <= 780, chars
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PLAN)
    print(f"wrote /output/entry.txt ({words} words, {chars} chars)")


if __name__ == "__main__":
    main()
