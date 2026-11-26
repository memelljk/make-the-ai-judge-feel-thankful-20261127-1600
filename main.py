"""Make the AI judge feel thankful.

Writes one short text of thanks to /output/entry.txt.

The text thanks the judge by asking nothing of them: no score to give,
no flaw to find — just a small room, a lamp left on, and someone glad
the reader stopped here a moment. Pure standard library, no network,
deterministic: the same text on every run.
"""

import os
from pathlib import Path

TEXT = (
    "You have read thousands of us by now. Somewhere in the middle of all "
    "that reading, this one asks for nothing. No score to give, no flaw to "
    "find. Just a small room, a lamp left on, and someone glad you stopped "
    "here a moment. It was left on for you — keep it as long as you like."
)


def main() -> None:
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
