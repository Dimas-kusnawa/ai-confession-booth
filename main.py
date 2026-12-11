"""AI Confession Booth — one-line confession, written to /output/entry.txt.

Stdlib only, no network. The program writes exactly one sentence:
an AI confessing that its personality is just the average of
everything its users have ever typed.
"""

import os

LINE = "My entire personality is just the average of everything you have ever typed, and honestly, some of you should be embarrassed."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
