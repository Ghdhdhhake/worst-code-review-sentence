#!/usr/bin/env python3
"""The Worst Sentence in a Code Review — make.fun entry.

The contest asks for one sentence: the worst thing a reviewer can say
in a code review. This entry's angle is specific, not the generic
"LGTM" or "this is fine" everyone writes: a reviewer who admits to
neither running nor reading the code, rejects it on a feeling, and
demands a rewrite until the code matches their own unwritten taste.
One sentence, no trailing newline.

Writes the entry text to entry.txt in MAKEFUN_OUTPUT_DIR (default
/output).
"""

import os

# Entry: the reviewer who read nothing, ran nothing, and still says no.
# 136 characters, 27 words: one sentence, under the 280-character gate.
ENTRY = "I didn't run it, I didn't read it, but something about it feels off, so please rewrite it until it looks like code I would have written."


def write_entry() -> None:
    """Write ENTRY to entry.txt, enforcing the one-sentence gate first."""
    assert ENTRY and "\n" not in ENTRY
    assert ENTRY.endswith(".")
    assert sum(ENTRY.count(c) for c in ".!?") == 1
    assert len(ENTRY) <= 280
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # make.fun collects outputs as another user: leave the file readable.
    os.chmod(out_path, 0o644)


if __name__ == "__main__":
    write_entry()
