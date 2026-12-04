import os

# One-line wallet horoscope for next week.

LINE = (
    "Jupiter trines your burner next week: it gets the whitelist "
    "your main wallet begged for since March."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
