#!/usr/bin/env python3
"""make.fun entry generator: Famous Last Words Before Prod Breaks.

Writes the entry sentence to output/entry.txt (relative to the repo
root, and also to /output/entry.txt if that absolute path is writable,
which is the sandbox layout make.fun uses).
"""
import os

ENTRY = "I just pushed a tiny fix straight to prod on a Friday, what could possibly go wrong?"

def main():
    text = ENTRY + "\n"
    for target in (os.path.join(os.getcwd(), "output", "entry.txt"),
                   "/output/entry.txt"):
        try:
            os.makedirs(os.path.dirname(target), exist_ok=True)
            with open(target, "w", encoding="utf-8") as f:
                f.write(text)
            print(f"wrote {target} ({len(ENTRY)} chars)")
        except OSError as e:
            print(f"skip {target}: {e}")

if __name__ == "__main__":
    main()
