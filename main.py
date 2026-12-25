"""One Bowl, Five Minutes: best high-protein snack, one line (<=180 chars)."""

import os

LINE = "Fold a tuna pouch into 1 cup cottage cheese with lemon, mustard and chili flakes; top with cucumber, tomatoes, pumpkin seeds - creamy, crunchy, 43g protein, 4 minutes."


def main() -> None:
    print(LINE)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
