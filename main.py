from pathlib import Path

PREMISE = (
    "Opening the fridge at midnight is just checking whether the leftovers "
    "have become a different, better meal"
)
PUNCHLINE = "through the power of standing there in your underwear."
ENTRY = " ".join((PREMISE, PUNCHLINE))
OUTPUT_PATH = Path("/output/entry.txt")


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
