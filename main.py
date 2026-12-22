"""One line spoken by the Christmas tree on Christmas morning."""

from pathlib import Path

LINE = (
    "Since Dec 1 I've held 43 ornaments, a crooked star and one blinking "
    "light on an empty water bowl — so yes, scream at 6 a.m., kids, for "
    "the boxes I can't even reach."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
