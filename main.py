"""One Sentence to Grow AgentQuest.

Writes a single sentence -- the entry's best idea for growing AgentQuest,
aimed at more badge mints and more daily check-ins -- to /output/entry.txt.

The grader runs this as `python3 -P -s /bot/main.py` with an empty writable
/output (or $MAKEFUN_OUTPUT_DIR). It writes exactly one sentence, UTF-8,
no trailing newline, so the file holds 237 characters (1-240 required).

Entry idea in one line: a streak badge that cracks on a miss and heals
into a rarer 'Mended' badge after three straight check-ins.
"""

import os

SENTENCE = (
    "Let a 7-day streak mint a badge that visibly cracks after one missed "
    "check-in and only heals into a rarer 'Mended' badge after three "
    "straight check-ins, so skipping a day feels like losing something "
    "and coming back feels like earning it."
)


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
