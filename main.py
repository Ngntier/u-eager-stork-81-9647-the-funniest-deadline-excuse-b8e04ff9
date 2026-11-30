"""Write the funniest deadline excuse to the grader's output file.

Stdlib only. The grader reads /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt), not the current directory.
"""

import os

LINE = (
    "I was two paragraphs from done when my cat walked across my keyboard "
    "and emailed my boss a blank file called 'FINAL'."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
