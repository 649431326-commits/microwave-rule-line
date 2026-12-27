#!/usr/bin/env python3
"""One polite rule for the shared office microwave."""

LINE = (
    "With sincere thanks, please wipe up your soup volcano, skip the "
    "fish sauna, and rescue your lunch at the first beep."
)


def validate(line: str) -> str:
    if not 1 <= len(line) <= 160:
        raise ValueError(f"line must be 1-160 characters, got {len(line)}")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not have surrounding whitespace")
    return line


def main() -> None:
    line = validate(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    except OSError:
        with open("./entry.txt", "w", encoding="utf-8") as fh:
            fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
