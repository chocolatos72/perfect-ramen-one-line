#!/usr/bin/env python3
"""One-line ramen recipe for the make.fun bounty.

Running this writes the recipe to entry.txt in the output
directory: $MAKEFUN_OUTPUT_DIR when set, otherwise /output.
The line is 141 characters, within the 1-200 character gate.
Ginger and garlic build the broth, the noodles cook apart so
their starch never clouds it, and the soft egg, spring onions
and chilli oil finish the bowl at the table.
"""

import os

RECIPE = (
    "Simmer broth with ginger and garlic, cook noodles separately, "
    "add soft egg, spring onions and chilli oil; assemble hot and "
    "slurp immediately."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(RECIPE)


if __name__ == "__main__":
    main()
