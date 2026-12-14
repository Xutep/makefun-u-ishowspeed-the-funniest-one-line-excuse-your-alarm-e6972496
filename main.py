import os

MAX_CHARS = 140

LINE = (
    "I rang at 7:00 sharp, you hit snooze nine times and threw me across "
    "the room, so I clocked out and let your boss handle the screaming today."
)


def validate(line: str) -> str:
    """Return `line` unchanged if it is a valid one-line entry."""
    assert line == line.strip(), "entry must not have surrounding whitespace"
    assert "\n" not in line and "\r" not in line, "entry must be a single line"
    assert 0 < len(line) <= MAX_CHARS, f"entry must be 1-{MAX_CHARS} characters"
    return line


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(validate(LINE) + "\n")


if __name__ == "__main__":
    main()
