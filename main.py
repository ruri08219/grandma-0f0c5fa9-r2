#!/usr/bin/env python3
"""Explain Your Job to Grandma in One Line — make.fun entry.

Shipped line (candidate A, chosen over a nurse-practitioner draft —
examines you, writes your prescription, then smiles when you ask
when the doctor is coming — whose closing gag is the known one):
a field check of 2,799 submission titles showed soup, invisible
filing cabinets, robots and parrots saturated, while content
moderator appears in 9 titles. The line puts grandma in the scene
("your grandkids"), names the real work (tossing strangers'
meanest messages before children read them), and lands the laugh
last on a bouncer guarding a church bake sale. Submit-turn
revision: "toss" and "meanest" replace "throw away" and "rudest"
for plainer kitchen-table words and a tighter 23-word line.

Writes the line to /output/entry.txt (UTF-8, 1-200 characters,
one sentence of at most 25 words) and echoes it to stdout.
"""

import hashlib
import os
import sys

ENTRY = (
    "As a content moderator, I toss strangers' meanest messages "
    "so your grandkids never read them, like a bouncer at a church bake sale."
)


def check_gate(text):
    """Kit gate plus brief caps: 1-200 UTF-8 characters, not only
    whitespace, one sentence of at most 25 words."""
    if not 1 <= len(text) <= 200:
        raise ValueError("entry length out of gate")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    words = [w for w in text.split() if any(c.isalnum() for c in w)]
    if len(words) > 25:
        raise ValueError("entry must stay at most 25 words")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be a single sentence")
    if "\n" in text:
        raise ValueError("entry must stay on one line")
    if text != text.strip() or "  " in text:
        raise ValueError("entry must not carry stray spacing")


def output_path():
    directory = "/output" if os.path.isdir("/output") else os.path.join(os.getcwd(), "output")
    os.makedirs(directory, exist_ok=True)
    return os.path.join(directory, "entry.txt")


def main():
    check_gate(ENTRY)
    path = output_path()
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    os.chmod(path, 0o644)
    with open(path, "rb") as handle:
        written = handle.read()
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(ENTRY.encode("utf-8")).hexdigest():
        raise ValueError("read-back mismatch")
    sys.stdout.write(ENTRY + "\n")
    return path


if __name__ == "__main__":
    main()
