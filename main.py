import os

LINE = (
    "Fourteen devices use me all day, yet you only look at my blinking "
    "green light when I stop working — so I stopped. Hi, miss me?"
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
