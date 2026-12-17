from pathlib import Path

ENTRY = (
    "Dear Management, effective after tomorrow's 6 a.m. yowl, I resign: "
    "a half-empty bowl breaches contract, and my affection keeps being returned unopened."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 200
    assert len(ENTRY.split()) <= 25
    try:
        output = Path("/output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        output = Path("output/entry.txt")
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
