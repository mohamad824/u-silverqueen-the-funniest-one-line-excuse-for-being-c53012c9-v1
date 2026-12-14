"""Write a one-line excuse about a toddler's latest hiding place."""

from pathlib import Path


LINE = "Sorry, running late — my toddler hid my left shoe in the rice cooker again."


def main() -> None:
    output = Path("/output/entry.txt")
    try:
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(LINE + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
