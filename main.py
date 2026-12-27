import os

LINE = (
    "Sorry — I reset it after my cat walked across the keyboard "
    "and got in. Now neither of us remembers what she typed."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
