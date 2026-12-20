import os

ENTRY = (
    "When the Wi-Fi dies, I declare a household emergency, ration my "
    "last 9% phone battery like wartime bread, and make my brother read "
    "the router manual aloud in a funeral voice until the blinking red "
    "light rises from the dead and apologises."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    os.chmod(path, 0o644)
    print(ENTRY)


if __name__ == "__main__":
    main()
