import os

ENTRY = "BTC $49,640 on Friday, Dec 18 — $571M of weekly ETF inflows snapped a six-week outflow streak at Fear & Greed 7, so shorts cover into $50,000."

OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def write_entry(text):
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        with open(OUTPUT_FILE, "w", encoding="utf-8") as handle:
            handle.write(text)
    except OSError:
        pass


def main():
    write_entry(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
