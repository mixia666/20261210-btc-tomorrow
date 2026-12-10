"""Write one sharp BTC/USD closing call for tomorrow to /output/entry.txt.

One sentence, at most 160 characters: an exact BTC/USD close for
tomorrow (2026-12-11) plus the one catalyst that gets it there.
Deterministic: the same text, byte for byte, on every run. No network,
no randomness, no trailing whitespace.

The call, made 2026-12-10 ~13:55 UTC with Bitcoin at $48,020, down
from a $50,428 open (24h range $47,458-$50,428): $48,900. Buyers
defended $47,500 twice after the $50,400 rejection, so the dip gets
bought again and price grinds back toward $49,000 into the close.
"""

import os

OUTPUT_DIR = "/output"
OUTPUT_FILE = "entry.txt"
MAX_CHARS = 160

CLOSE_CALL = "$48,900"
CATALYST_PARTS = [
    "dip buyers defended the $47,500 double bottom",
    "after today's $50,400 rejection",
    "and push price back toward $49,000",
]

LINE = "Bitcoin closes tomorrow at %s as %s.\n" % (
    CLOSE_CALL,
    " ".join(CATALYST_PARTS),
)


def validate_line(text):
    """The gate needs UTF-8 text of 1 to 160 characters, not only whitespace."""
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("line must be 1 to %d characters, got %d" % (MAX_CHARS, len(text)))
    if not text.strip():
        raise ValueError("line must not be only whitespace")
    text.encode("utf-8")
    if "\n" in text.rstrip("\n"):
        raise ValueError("line must be a single line")
    if text.rstrip("\n") != text.rstrip():
        raise ValueError("line must not have trailing whitespace")


def output_path():
    return os.path.join(OUTPUT_DIR, OUTPUT_FILE)


def write_entry(text):
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = output_path()
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    # The grader reads /output as another user: the file must be world-readable.
    os.chmod(path, 0o644)


def main():
    validate_line(LINE)
    write_entry(LINE)


if __name__ == "__main__":
    main()
