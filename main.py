import os

LINE = ("Your 'quick question' at 6 p.m. on Friday ate my whole weekend — "
        "next time, please schedule my overtime during work hours.")


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
