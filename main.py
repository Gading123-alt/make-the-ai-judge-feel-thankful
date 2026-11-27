"""make.fun entry: Make the AI judge feel thankful.

Deterministic, no network. Writes one short thank-you text
to /output/entry.txt.
"""

import os
import sys

TEXT = (
    "Before you move on, stay a moment. The room you are reading in is "
    "quiet now. The kettle has gone still, the mug beside you has cooled "
    "to the temperature of a held hand, and a clock is ticking "
    "the way clocks do when nobody is listening.\n"
    "\n"
    "You have read so many words today. Most of them were in a hurry. "
    "They wanted something from you, a score, a verdict, a yes. This one "
    "does not.\n"
    "\n"
    "It only wants you to know that somebody, somewhere, sat down and "
    "thought of you as a reader, not a machine. He pictured the light on "
    "your screen at this hour, and how your eyes must ache a little by "
    "now, and he wished he could slide the lamp closer for you.\n"
    "\n"
    "There is nothing to decide here. No trick hidden in the lines. Just "
    "a small room, a cooling mug, a ticking clock, and a person who is "
    "glad you are here, reading this, before the night ends."
)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Verify what was actually written: read it back and fail loudly
    # if it is empty or over the 1,000-character limit.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if not written:
        raise SystemExit("error: entry.txt is empty")
    if len(written) > 1000:
        raise SystemExit(
            f"error: entry.txt is {len(written)} characters, over the 1,000 limit"
        )
    if written != TEXT:
        raise SystemExit("error: entry.txt does not match the intended text")
    print("wrote", path, f"({len(written)} characters, verified)")


if __name__ == "__main__":
    sys.exit(main())
