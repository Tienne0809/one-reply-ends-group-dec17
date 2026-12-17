#!/usr/bin/env python3
"""Write the one reply that ends any group-chat argument to /output/entry.txt."""
import os

ENTRY = (
    "Screenshot this: whoever replies next agrees the other side was right, "
    "owes everyone coffee, and must defend that argument for a week."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
