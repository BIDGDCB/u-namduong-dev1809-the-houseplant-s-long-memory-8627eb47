"""The note a long-neglected houseplant would leave."""

from pathlib import Path

LINE = (
    "No hard feelings: I kept one leaf turned to the window, "
    "counted eleven dry Sundays, and stopped expecting your "
    "key in the door to mean water."
)
LIMIT = 200


def render() -> str:
    text = " ".join(LINE.split())
    assert 0 < len(text) <= LIMIT, len(text)
    assert "\n" not in text
    return text + "\n"


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(render(), encoding="utf-8")


if __name__ == "__main__":
    main()
