"""One-Line Language Roast: write a single roast line to entry.txt.

The roast targets C++ and its famously enormous template error messages:
a single misplaced angle bracket can make the compiler answer with an
error longer than the program that caused it, written in templateese
no human speaks. Deterministic, stdlib only.
"""

import os

ROAST = (
    "In C++, a single misplaced angle bracket earns an error message "
    "longer than your program, written in a dialect no human speaks."
)


def main() -> None:
    # Self-check against the competition gate: 1 to 160 characters,
    # not only whitespace, exactly one line.
    if not (1 <= len(ROAST) <= 160) or not ROAST.strip() or "\n" in ROAST:
        raise ValueError("roast fails the 1-160 character one-line gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ROAST)


if __name__ == "__main__":
    main()
