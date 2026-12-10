"""Office Joke-Off entry: one original joke about office life.

Prints exactly one sentence (81 chars) to the make.fun output file.
Standard library only.
"""

import os

LINE = "We hold a daily standup to clear blockers, but the standup itself is the blocker."


def check_line(line):
    if not line.strip():
        raise ValueError("entry must not be blank")
    if line.count(".") != 1 or not line.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    if len(line) >= 200:
        raise ValueError("entry must be under 200 characters")


def main():
    check_line(LINE)
    out_dir = os.environ["MAKEFUN_OUTPUT_DIR"]
    os.makedirs(out_dir, exist_ok=True)
    # No trailing newline: entry.txt must be byte-identical to LINE (81 chars)
    # so the README quote and the gate's 1-199 char check agree exactly.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
