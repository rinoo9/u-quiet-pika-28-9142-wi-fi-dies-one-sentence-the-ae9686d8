import os
from pathlib import Path

ENTRY = (
    "When our Wi-Fi died at 8:47, Dad restarted the router three times, "
    "Mom blamed my $40 game download, and Grandma finally confessed her "
    "'two-minute weather check' had quietly spent $63 and two hours on bingo in the kitchen all along."
)


def main():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
