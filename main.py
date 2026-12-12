"""Write a one-line Yelp review from a packet of instant noodles."""

import os

ENTRY = (
    "2/5 stars: at 2:07 he boiled me in a vinegar kettle, vowed "
    "'new life tomorrow,' ate my seasoning dry off his palm, then let "
    "the smoke alarm rate him lower."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    output_path = "/output/entry.txt"
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    os.chmod(output_path, 0o644)


if __name__ == "__main__":
    main()
