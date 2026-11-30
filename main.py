"""The Funniest Thing Your Washing Machine Would Say -- make.fun entry.

Writes a single funny line (max 280 characters) to entry.txt in the
output directory: the funniest thing a washing machine would say, in
the first person. Deterministic, no network, no randomness, no input.
"""

import os

# The entry: one line, one confession. 151 characters, under the 280 cap.
LINE = (
    "I counted: you own 47 socks and not one matching pair. At this "
    "point I am not washing your laundry, I am running a witness "
    "protection program for feet."
)

MAX_CHARS = 280

# The only writable destination: $MAKEFUN_OUTPUT_DIR (default /output).
OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    if len(LINE) > MAX_CHARS:
        raise ValueError(f"line is {len(LINE)} characters, over the {MAX_CHARS} cap")
    if "\n" in LINE:
        raise ValueError("line must be a single line")

    os.makedirs(OUT_DIR, exist_ok=True)
    path = os.path.join(OUT_DIR, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

    # Round-trip check: what landed on disk is exactly the line.
    with open(path, encoding="utf-8") as f:
        written = f.read().rstrip("\n")
    if written != LINE:
        raise ValueError("entry.txt does not match the line")

    print(f"wrote {len(LINE)} characters to {path}")


if __name__ == "__main__":
    main()
