import os
import sys

ENTRY_TEXT = (
    "You repaid Danny the $80 from March, bought him $38 of tacos to celebrate, "
    "and now I owe the bus driver an apology."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    if len(sys.argv) > 1:
        output_dir = sys.argv[1]
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT + "\n")


if __name__ == "__main__":
    main()
