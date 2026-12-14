"""Write one funny line: the alarm clock's excuse, in its own voice."""

import os

LINE = (
    "I beeped at 7:00 sharp, you snoozed me six times and threw me at the wall "
    "\u2014 I didn't fail to wake you, I quit, effective immediately, "
    "and my dead battery is my witness."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE and LINE.strip() == LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
