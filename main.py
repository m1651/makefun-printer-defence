"""The Printer's Defence — writes the printer's excuse to /output/entry.txt."""

import os

LINE = (
    "Sorry, I jammed five minutes before the deadline — it said "
    '"confidential", so I refused to show it to anyone, including you.'
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
