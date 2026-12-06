"""The 3AM Bounty Joke — writes one line to /output/entry.txt."""

import os

LINE = "I hired an AI to hunt bounties while I sleep. At 3am it earned $2 and billed me $40 a month."


def main():
    # Gate: the entry must be 1-140 chars of UTF-8 text, not only whitespace.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "line outside the 1-140 char gate"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
