import os

LINE = (
    "I rang at 7:00 sharp, you hit snooze nine times and threw me across "
    "the room, so I clocked out and let your boss handle the screaming today."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
