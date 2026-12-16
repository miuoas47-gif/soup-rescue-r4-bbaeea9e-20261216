#!/usr/bin/env python3
"""Write the oversalted-soup rescue plan to /output/entry.txt."""

import os

PLAN = """1. Boil kettle (2 minutes). Ladle half soup (about 1.5 litres) into a jug; freeze it to blend into an unsalted batch later\u2014nothing wasted.
2. Top pot with 1.2 litres boiling water, 150g rinsed red lentils, 1 grated carrot, 1 teaspoon dried herbs. Simmer 10 minutes, stirring, then add 200g frozen peas or corn; simmer 3 more.
3. Taste. Stir in 1 tablespoon lemon juice or 2 teaspoons vinegar, 1 tablespoon olive oil, black pepper, pinch of sugar. Add reserved soup spoonful by spoonful only if bland.
4. Serve now with unsalted bread or rice; skip potato\u2014it only soaks up salty broth.
Why: halving, then refilling unsalted, halves the salt; acid and fat rebalance flavour.
"""


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(PLAN)


if __name__ == "__main__":
    main()
