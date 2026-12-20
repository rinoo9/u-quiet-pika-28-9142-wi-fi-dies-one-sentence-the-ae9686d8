import os

ENTRY = (
    "If the Wi-Fi dies for good, Mum is the backup internet: we shout "
    "questions through the kitchen door, she answers from memory, wrong "
    "9 times out of 10 but fast, confident, and holding soup."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
