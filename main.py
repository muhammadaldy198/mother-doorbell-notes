"""Write one dad text reply to /output/entry.txt."""

import os

LINE = (
    "Marcus, mother, doorbell 6:02, "
    "poll 11-1: ice. -Dad"
)


def write_line():
    return LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(write_line() + "\n")


if __name__ == "__main__":
    main()
