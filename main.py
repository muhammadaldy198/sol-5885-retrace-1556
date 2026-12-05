import os

# The call anchors on Friday's capitulation range and today's higher low.

ENTRY = (
    "SOL closes tomorrow at $58.85, the exact 38.2% retrace of Friday's "
    "$69.90-to-$52.00 flush; today's $54.70 higher low shows forced sellers "
    "are exhausted, so thin Sunday books favor short-covering over fresh "
    "supply. A close below $54.70 invalidates it."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
