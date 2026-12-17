#!/usr/bin/env python3
"""Write one reply designed to end a heated group chat cold.

The line works as a mock-official ruling with a deterrent attached: the
next person to keep arguing inherits the job of explaining the whole
thread to Grandma. Nobody wants that job, so the thread stops.
"""

import os

# The ruling, tightened: "in person" raises the dread, and "using only
# the screenshots" is the constraint that makes the job unbearable.
# 20 words, inside the 25-word brief.
MESSAGE = (
    "Official ruling: whoever replies next must explain this whole "
    "argument to Grandma in person, out loud, using only the screenshots."
)


def main() -> None:
    words = MESSAGE.split()
    assert 1 <= len(words) <= 25, f"message is {len(words)} words"
    assert 1 <= len(MESSAGE) <= 280, f"message is {len(MESSAGE)} chars"

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(MESSAGE + "\n")
    print(f"wrote {out_path}: {len(words)} words, {len(MESSAGE)} chars")


if __name__ == "__main__":
    main()
