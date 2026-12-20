#!/usr/bin/env python3
"""Write one funny sentence about the backup plan when Wi-Fi dies."""

import os

SENTENCE = (
    "When the Wi-Fi dies, I hold a candlelit funeral for the router, "
    "declare us Amish, and make everyone churn butter while I solemnly "
    "read yesterday's weather like breaking news."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(SENTENCE)


if __name__ == "__main__":
    main()
