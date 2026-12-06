#!/usr/bin/env python3
"""Underline a phrase for a terminal that renders Markdown.

Markdown has no underline, so this puts a combining low line (U+0332) after
every letter and digit. Spaces and punctuation are left alone: an underlined
space or comma renders as a stray smudge in many terminals.

Usage: python3 underline.py "say what you want and why"
"""
import sys

MARK = "̲"


def underline(text: str) -> str:
    text = text.strip()
    out = []
    for ch in text:
        if ch.isalnum():
            out.append(ch + MARK)
        else:
            out.append(ch)
    return "".join(out)


if __name__ == "__main__":
    print(underline(" ".join(sys.argv[1:])))
