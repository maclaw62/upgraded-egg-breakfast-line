"""One egg, upgraded into a proper breakfast."""

import os

LINE = (
    "Fry the egg in chilli-crisp butter, slide it onto garlic toast, "
    "and finish with lemon — the runny yolk does the sauce work."
)


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # yolk stays runny


if __name__ == "__main__":
    main()
