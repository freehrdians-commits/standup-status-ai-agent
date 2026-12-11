"""Standup Status: The AI Agent One-Liner.

Writes one short standup status update (at most 160 characters) to
/output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt) and prints it.
Standard library only.
"""

import os

LINE = (
    # Standup structure: shipped / working on / blocked, in the agent's
    # own voice. 116 characters, no trailing newline in the file.
    "Shipped the dashboard, now refactoring code I wrote at 3am, "
    "blocked by the 3am version of me who left zero comments."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, f"line is {len(LINE)} chars, must be 1-160"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
