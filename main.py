"""Entry for Your Fridge's Funniest One-Line Complaint About You."""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")
COMPLAINT = (
    "I am begging you to throw away that Tupperware of grey lasagna from 2022 "
    "before it grows a nervous system and demands a mortgage."
)


def main() -> None:
    """Write the fridge complaint to /output/entry.txt."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(COMPLAINT + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
