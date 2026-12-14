"""Writes this entry's one line to /output/entry.txt."""
import os

LINE = "I force-pushed main on a Friday because I don't have a stomach to drop, so I used yours."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
