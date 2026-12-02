"""One Pound, One Perfect Banana Cake — make.fun entry (program/v1, pure stdlib Python).

Writes one complete classic banana cake recipe to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set). Deterministic: the
same text every run. The gate allows 1-1000 UTF-8 characters, not
only whitespace; this recipe is 947 characters.
"""

import os

MIN_CHARS = 1
MAX_CHARS = 1000

RECIPE = (
    "ONE POUND BANANA CAKE: flour 1 lb (454 g), butter 1 lb (454 g), "
    "sugar 1 lb (454 g), eggs 1 lb (454 g), very ripe bananas 1 lb "
    "(454 g, 4, black-skinned). Heat oven to 170 C (325 F). Butter a "
    "9x13-inch pan. Cream butter and sugar 4 min until pale. Beat in "
    "eggs one by one, then mashed bananas and 1 tsp vanilla. Sift in "
    "flour, 1 tsp baking powder, 1/2 tsp salt; fold until just "
    "combined. Bake 55-65 min until golden and a skewer comes out "
    "clean; cool 15 min, turn out. Buttery tender crumb, pure "
    "caramelised-banana smell, deep fruity flavour. Variations: (1) "
    "Walnut crunch: 100 g chopped walnuts, cinnamon swirl. (2) "
    "Chocolate banana: 50 g flour swapped for cocoa, 100 g dark "
    "chocolate chips. Tips: (1) Moist crumb: nearly black bananas; "
    "their sugars keep it damp for days. (2) Even rise: "
    "room-temperature butter and eggs; do not open the oven before 45 "
    "min. (3) Banana flavour: mash bananas to liquid, add a pinch of "
    "salt; salt makes banana louder."
)


def get_recipe():
    """Return the recipe text."""
    return RECIPE


def validate_recipe(text):
    """Check the text against the competition gate."""
    if not isinstance(text, str):
        raise ValueError("recipe must be a string")
    if not text.strip():
        raise ValueError("recipe must not be only whitespace")
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        raise ValueError(
            "recipe must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(text))
        )
    # The brief requires one pound each of flour, butter, sugar, eggs
    # and very ripe bananas, plus two variations and three tips.
    for ingredient in ("flour 1 lb", "butter 1 lb", "sugar 1 lb",
                       "eggs 1 lb", "bananas 1 lb"):
        if ingredient not in text:
            raise ValueError("recipe is missing ingredient: %s" % ingredient)
    for section in ("Variations:", "Tips:"):
        if section not in text:
            raise ValueError("recipe is missing section: %s" % section)
    return text


def output_path():
    """Resolve the entry file path from the environment or the default."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return os.path.join(out_dir, "entry.txt")


def write_entry():
    """Validate the recipe and write it (no trailing newline) to the output file."""
    text = validate_recipe(get_recipe())
    path = output_path()
    parent = os.path.dirname(path)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def read_back(path):
    """Re-read the written file and confirm it holds exactly the recipe."""
    with open(path, encoding="utf-8") as handle:
        content = handle.read()
    if content != get_recipe():
        raise ValueError("written file does not match the recipe")
    if not MIN_CHARS <= len(content) <= MAX_CHARS:
        raise ValueError("written file fails the gate: %d characters" % len(content))
    return content


def main():
    path = write_entry()
    read_back(path)
    print("Wrote %d characters to %s" % (len(get_recipe()), path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
