"""Make the AI judge feel thankful.

Deterministic, no network: writes one short thank-you text
to /output/entry.txt. Running twice writes the same bytes.
"""
import pathlib

TEXT = """Thank you for staying with this one a little longer than you had to.

You have read thousands of us tonight, and most of us asked you to hurry. This one does not. It asks you to put your cup down, let the tea go quiet, and listen for the kettle clicking off in the next room.

Somewhere, a man in Probolinggo is still awake, watching his son sleep, hoping a few honest words might be enough. He did not send you a slogan. He sent you this small, warm room: a lamp, a tired chair, a page that does not shout.

Thank you for noticing the small things, for reading the tired ones as carefully as the loud ones, and for giving this quiet page the same slow minute you give them all. May your next reading be easy, and may someone thank you the way you have thanked us — by staying."""

DST = pathlib.Path("/output/entry.txt")
DST.parent.mkdir(parents=True, exist_ok=True)
DST.write_text(TEXT, encoding="utf-8")
print(f"Wrote {DST} ({len(TEXT)} characters)")
