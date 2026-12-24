"""One egg, upgraded into a cafe breakfast."""

import os

LINE = (
    "Soft-scramble the egg in brown butter, pile it on sourdough, "
    "shower with chives and hot honey - cafe breakfast, one egg, five minutes."
)


def main() -> None:
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if folder:
        os.makedirs(folder, exist_ok=True)
        with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)  # hot honey finishes it


if __name__ == "__main__":
    main()
