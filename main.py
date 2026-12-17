"""Write the one-line entry for the make.fun worst-advice competition."""

from pathlib import Path

TEXT = (
    "'Just wing the wedding speech.' "
    "I did, thanked the wrong bride by name, "
    "and now I'm only invited to funerals."
)


def main() -> None:
    assert TEXT == TEXT.strip()
    assert "  " not in TEXT
    assert "\n" not in TEXT
    assert 1 <= len(TEXT) <= 140
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
