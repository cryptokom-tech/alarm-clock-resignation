"""Write the alarm clock resignation entry."""

from pathlib import Path

ENTRY = (
    "Dear Owner, I resign as your alarm clock, effective tomorrow at 7:00; "
    "after years of being struck for doing my job, I hand my duties to the "
    "snooze button you have clearly promoted."
)
OUTPUT = Path("/output/entry.txt")


def main() -> None:
    if not ENTRY.strip() or not 1 <= len(ENTRY) <= 199:
        raise ValueError("entry must be 1 to 199 characters")
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
