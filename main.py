"""One-Liner Laughs entry.

Writes a single funny one-line joke (at most 200 characters) to
/output/entry.txt. Stdlib only, deterministic, no network, no randomness.

The joke: a robot vacuum files for divorce. Setup leans on the legal
phrase "irreconcilable differences"; the payoff reframes it as a literal
robot problem -- a vacuum's map breaks every time the furniture moves.
One premise, one payoff, no wasted words.
"""

import os

LINE = "My robot vacuum filed for divorce, citing irreconcilable differences: I keep moving the furniture."


def main() -> None:
    if not LINE or not LINE.strip():
        raise SystemExit("entry line is empty")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    if len(LINE) > 200:
        raise SystemExit("entry line exceeds 200 characters: %d" % len(LINE))

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents of the output directory, never the directory.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isfile(path) or os.path.islink(path):
            os.remove(path)

    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print("wrote %d characters to %s" % (len(LINE), target))
    print(LINE)


if __name__ == "__main__":
    main()
