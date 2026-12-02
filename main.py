#!/usr/bin/env python3
"""Late Line, Big Laugh.

Writes a single one-line excuse for being late to work to
/output/entry.txt. Python standard library only, deterministic.
"""

LINE = "I followed my GPS to work and it took me to my old job. I quit again on the way back."


def main():
    # Self-check the competition gate before writing: 1-140 chars,
    # a single line, and not only whitespace.
    if not (1 <= len(LINE) <= 140):
        raise ValueError("entry line must be 1-140 characters")
    if "\n" in LINE or "\r" in LINE:
        raise ValueError("entry line must be a single line")
    if not LINE.strip():
        raise ValueError("entry line must not be only whitespace")
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
