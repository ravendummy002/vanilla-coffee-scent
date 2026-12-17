"""Luxury vanilla coffee room scent recipe.

Writes the recipe to /output/entry.txt and prints it.
"""

import os

RECIPE = """Velvet Lobby Simmer: Vanilla Coffee Room Scent
750 ml water, 3 tbsp whole coffee beans coarsely cracked, 1 split vanilla pod (or 2 tsp extract), 2 tbsp dark brown sugar, 3 orange peel strips (6 cm, no pith), 1 cinnamon stick (5 cm), 1 tsp cocoa nibs, 1/8 tsp salt.

1. Put all but vanilla in a small pan.
2. Warm to a bare simmer, pinhead bubbles at rim, never boiling.
3. Off heat 2 min, add vanilla, then lowest heat 35-45 min; top up 100 ml hot water if it drops a third.
4. Switch off, steam drifts 10 min; scent lasts ~2 hours.

Brass lamps, hushed lounge, dusk: vanilla cream leads, coffee hums beneath, caramel-orange glints at edges.

Room scent only: do not drink or apply to skin; no flammable solvents; never leave unattended.
"""


def main() -> None:
    output_path = "/output/entry.txt"
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(RECIPE)
    print(RECIPE, end="")


if __name__ == "__main__":
    main()
