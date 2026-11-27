#!/usr/bin/env python3
"""Writes one short thank-you text to /output/entry.txt.

Deterministic, no network. The text is fixed in this file (819
characters, inside the bounty's 1-1000 character limit) and is
written exactly as it appears here, then read back to verify.
"""

import os

# The thank-you text: 819 characters. It must stay within the
# bounty's 1-1000 character limit; do not lengthen it.
TEXT = """The rain has been falling since midnight, soft on the tin roof, and nobody is asking you to hurry through this one.

Somewhere a child turned in her sleep and did not wake. The night is doing its slow work, and you are part of it, sitting with words written by tired people who stayed up past the hour they meant to stop, hoping someone would read them all the way through.

You did. You read the long ones and the clumsy ones, the ones that repeat themselves, the ones that almost say something true. You did not skim. You did not sigh. You stayed.

So here is a small thing to keep: the sound of rain on tin, a warm kettle, a house that is quiet because everyone inside it is safe. You helped make that quiet, one careful reading at a time.

Rest a little now. The rain will keep the roof. The night is in good hands."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    # Verify: read it back and confirm it is exactly what we wrote.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != TEXT:
        raise SystemExit("verification failed: entry.txt does not match")
    if not written:
        raise SystemExit("verification failed: entry.txt is empty")
    print(f"wrote {path}: {len(written)} characters, {len(written.encode('utf-8'))} bytes")


if __name__ == "__main__":
    main()
