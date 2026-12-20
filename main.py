import os
from pathlib import Path

ENTRY = (
    "Our Wi-Fi backup plan is Dad reading the router manual aloud like a "
    "bedtime story, Mom rationing her $40 phone hotspot by the minute, and "
    "Grandma dealing bingo cards until the neighbours' network reappears out of pity for us all."
)


def main():
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    target = folder / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
