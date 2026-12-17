"""Explain a modern job to grandma in one line: writes /output/entry.txt."""

import os

LINE = (
    "Grandma, I'm a cloud engineer: I keep everyone's photos in invisible "
    "sky cabinets, and when one tips over at 3 a.m., they call me."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
