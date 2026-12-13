import argparse
import math
import os
import re


def reading_time(text: str, words_per_minute: int) -> tuple[int, int]:
    if words_per_minute < 1:
        raise ValueError("WORDS_PER_MINUTE must be a positive integer.")
    words = len(re.findall(r"\b[\w]+(?:['’-][\w]+)*\b", text))
    if words == 0:
        raise ValueError("Supply text containing at least one word.")
    return words, math.ceil(words / words_per_minute)


def main():
    parser = argparse.ArgumentParser(description="Estimate reading time locally.")
    parser.add_argument("text")
    parser.add_argument("--wpm", type=int, default=os.getenv("WORDS_PER_MINUTE", "200"))
    args = parser.parse_args()
    try:
        words, minutes = reading_time(args.text, args.wpm)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"{words} words / approximately {minutes} min at {args.wpm} words per minute")
