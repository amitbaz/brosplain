#!/usr/bin/env python3
"""Prepare a right-to-left (Hebrew, Arabic, Persian, Urdu...) turn for display.

Text is stored in logical order; the screen decides the direction of each
line from its first "strong" character. A line that starts with an emoji,
a markdown marker or an English word can then flip to left-to-right, and
punctuation after an English word jumps to the wrong end of the line.

This script adds invisible RIGHT-TO-LEFT MARKs (U+200F):
  * at the start of the text of every line that contains RTL letters
    (after markdown markers like "> " or a diff "- " / "+ ", so blockquotes
    and diff colors still work);
  * between an English word or `code` and the punctuation right after it,
    so the period stays at the end of the sentence.

It never changes the visible characters.

Usage:
  python3 rtl.py turn.md          # prints the fixed text
  cat turn.md | python3 rtl.py
"""
import re
import sys

RLM = "‏"
RTL_CHARS = re.compile(r"[֐-ࣿיִ-﷿ﹰ-﻿]")
# markdown prefixes that must stay first on the line
PREFIX = re.compile(r"^(\s*(?:>\s?)*(?:[-+](?=\s))?\s*)")
# LTR letter/digit, closing backtick or bold/italic star, then punctuation
# that is not inside a number
LTR_THEN_PUNCT = re.compile(r"(?<=[A-Za-z0-9`*_])(?=[.,!?:;…)\"'](?!\d))")  # (?!\d): leave 1,000 and 3.5 alone


def fix_line(line: str, in_code: bool) -> str:
    if not RTL_CHARS.search(line) or RLM in line:
        return line
    m = PREFIX.match(line)
    head, body = line[: m.end()], line[m.end():]
    if not in_code:
        body = LTR_THEN_PUNCT.sub(RLM, body)
    return head + RLM + body


def fix(text: str) -> str:
    out, in_code = [], False
    for line in text.split("\n"):
        if line.strip().startswith("```"):
            in_code = not in_code
            out.append(line)
            continue
        out.append(fix_line(line, in_code))
    return "\n".join(out)


if __name__ == "__main__":
    src = open(sys.argv[1], encoding="utf-8").read() if len(sys.argv) > 1 else sys.stdin.read()
    sys.stdout.write(fix(src))
