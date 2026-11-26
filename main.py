#!/usr/bin/env python3
"""Make the Judge Laugh in One Line — tournament winner (V2, proxy rate 0.640).

Writes the winning one-liner to /output/entry.txt. Deterministic, no
network, no input: the line is the finals winner of a 38-candidate
proxy-judge tournament (deepseek-v4.1-flash-free judging on the published
judge brief), beating V1 (0.620) and C02 (0.590).
"""
import os

LINE = "My smart fridge ordered milk by itself. I now have a roommate who judges my midnight snacks."


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1 to 200 characters.
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
