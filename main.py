"""The Funniest Deadline Excuse — one-liner entry.

Writes a single spoken-style excuse to entry.txt: the report is done,
but it lives on the office laptop while its owner is sitting at home.
One concrete detail, one surprise turn, no stock apology.
The joke works by escalation: each short sentence narrows the excuse
from "the report is done" to "the laptop is at work" to the speaker
admitting they are at home — the punchline is the speaker, not the laptop.
Stdlib only.
"""

import os

LINE = (
    "The report's finished. It's on my work laptop. "
    "My work laptop is at work. I am at home."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
