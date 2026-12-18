#!/usr/bin/env python3
"""Write the entry line to entry.txt.

Honours --output (a file path) and MAKEFUN_OUTPUT_DIR (a directory);
defaults to /output/entry.txt.
"""
import argparse
import os

ENTRY = 'Your voice typing app keeps vandalizing my stern complaint to the landlord with "good boy, drop the soggy pinecone.'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--output", default=None)
    parser.add_argument("--input", default=None)
    args = parser.parse_args()

    if args.output:
        out_path = args.output
    else:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out_path = os.path.join(out_dir, "entry.txt")

    # Gate guard: UTF-8 text of 1 to 200 characters, not only whitespace.
    if not (1 <= len(ENTRY) <= 200) or not ENTRY.strip():
        raise ValueError("entry fails the 1-200 character gate")
    ENTRY.encode("utf-8")

    out_dir = os.path.dirname(os.path.abspath(out_path))
    os.makedirs(out_dir, exist_ok=True)
    # Atomic write: write to a temp file in the same directory, then rename.
    tmp_path = out_path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, out_path)


if __name__ == "__main__":
    main()
