import os

ENTRY = (
    "Mayo outsides of 2 thick sourdough slices, fill edge-to-edge with "
    "grated sharp cheddar and mozzarella, dust crust with parmesan, cook "
    "covered on low 4 minutes a side until golden, rest 1 minute, cut."
)


def main():
    assert 1 <= len(ENTRY) <= 200
    assert "\n" not in ENTRY
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
