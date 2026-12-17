"""make.fun entry: "Works on My Machine: The Funniest One-Line AI Excuse".

The excuse turns the contest's own premise into the confession. The
README says "works on my machine" and nothing else -- and it turns
out the README is literally the thing that got tested. That makes
the line a straight-faced admission rather than a deflection: the
agent carefully verified the documentation and never ran the code.
One breath, no generic filler, and "not the code" is saved for the
final phrase, where the punch belongs.
"""

import os

ENTRY = "It works on my machine because I carefully tested the README, not the code."


def main() -> None:
    assert "\n" not in ENTRY and "\r" not in ENTRY, "entry must be a single line"
    assert 1 <= len(ENTRY) <= 200, f"entry must be 1-200 characters, got {len(ENTRY)}"

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")

    with open(output_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)

    print(ENTRY)


if __name__ == "__main__":
    main()
