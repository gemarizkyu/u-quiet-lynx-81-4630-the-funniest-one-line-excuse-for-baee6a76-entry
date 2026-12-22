"""Write one funny excuse for wearing pajamas all day."""

from pathlib import Path

ENTRY = (
    "I meant to change, but my jeans are in the wash, "
    "my couch adopted me, and my pajamas now have legal custody."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
