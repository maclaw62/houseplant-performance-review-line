"""A houseplant files its annual performance review of its owner."""

import os

LINE = (
    "Review: waters me like a rumour - rarely, and only when guests "
    "are coming; promotion denied, sunlight requested."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        entry_path = os.path.join(output_dir, "entry.txt")
        with open(entry_path, "w", encoding="utf-8") as handle:
            handle.write(LINE + "\n")
    print(LINE)  # the plant has spoken; HR has been notified


if __name__ == "__main__":
    main()
