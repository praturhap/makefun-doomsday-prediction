import os

ENTRY = (
    "29 February 2100: the universe wrongly schedules a leap day, "
    "finds no such date exists, and is rejected as an invalid entry."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
