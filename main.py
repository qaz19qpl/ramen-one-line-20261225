import os
import sys

# One sentence, 199 characters: broth, noodles, toppings, finishing oil.
RECIPE = (
    "Simmer 500ml dashi-chicken broth with 2 tbsp soy tare, 1 tbsp miso, "
    "ginger; boil fresh alkaline noodles 90s; top chashu, jammy 6½-min "
    "egg, scallions, nori; spoon chili oil bloomed on raw garlic last."
)


def main():
    print(RECIPE)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(RECIPE)
    except OSError:
        pass
    sys.exit(0)


if __name__ == "__main__":
    main()
