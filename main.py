#!/usr/bin/env python3
"""Toddler's One-Line Negotiation — prints a single toddler bedtime line."""

MAX_LENGTH = 120

LINE = "Deal, Mama: I sleep when I count to three — one, two, one-more-story, three."


def validate(line: str) -> str:
    """Return the line if it is a single line within the length limit."""
    if "\n" in line or "\r" in line:
        raise ValueError("Entry must stay truly one line.")
    if not line.strip():
        raise ValueError("Entry must not be empty.")
    if len(line) > MAX_LENGTH:
        raise ValueError(f"Entry is {len(line)} characters; limit is {MAX_LENGTH}.")
    return line


def main() -> None:
    print(validate(LINE))


if __name__ == "__main__":
    main()
