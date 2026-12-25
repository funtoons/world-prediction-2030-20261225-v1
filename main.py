"""Write the one-line 2030 prediction entry."""

import os

ENTRY = (
    "In 2030, my fridge, watch, and toilet will vote 3-to-1 on what I eat; "
    "I'll be the only device at home without admin access."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 180
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
