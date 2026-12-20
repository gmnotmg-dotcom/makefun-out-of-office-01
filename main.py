#!/usr/bin/env python3
# Entry for: The Funniest One-Line Out-of-Office Auto-Reply (make.fun).
import os

LINE = (
    "I'm out of office until Monday. Urgent? Lower your standards and "
    "handle it yourself. Not urgent? Perfect, it can wait until Monday "
    "like the rest of us."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
