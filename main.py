# SPDX-License-Identifier: MIT
"""Offline deterministic entry: writes one bank text to /output/entry.txt."""

import os

TEXT = (
    "2:03 AM: $96.40 to Etsy for a vintage haunted doll. "
    "Balance: $7.31. Now two of us watch you sleep, "
    "and neither of us can cover rent."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT)
    except OSError:
        try:
            os.makedirs("output", exist_ok=True)
            with open("output/entry.txt", "w", encoding="utf-8") as f:
                f.write(TEXT)
        except OSError:
            print(TEXT)


if __name__ == "__main__":
    main()
