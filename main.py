"""One line that explains a modern job to grandma; writes /output/entry.txt."""

import os

LINE = (
    "Grandma, I mend the invisible sky cupboards where everyone's photos "
    "sleep, usually at 3 a.m. when one topples and my phone starts ringing."
)


def main():
    os.makedirs("/output", exist_ok=True)
    target = "/output/entry.txt"
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
