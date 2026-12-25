from pathlib import Path

ENTRY = "Per the 1998 manual you never read, setting 4 means four minutes, not medium-gold, so technically I executed your arson order flawlessly."
MIN_LENGTH = 1
MAX_LENGTH = 160
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    if not MIN_LENGTH <= len(ENTRY) <= MAX_LENGTH:
        raise ValueError(
            f"Entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, got {len(ENTRY)}."
        )
    if "\n" in ENTRY:
        raise ValueError("Entry must be a single line.")
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(ENTRY, encoding="utf-8")
    print(ENTRY)
    print(f"({len(ENTRY)} characters)")


if __name__ == "__main__":
    main()
