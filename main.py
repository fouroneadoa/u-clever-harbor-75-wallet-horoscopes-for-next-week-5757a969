"""Wallet Horoscopes for Next Week — one-line horoscope for a crypto wallet.

Writes the winning line to MAKEFUN_OUTPUT_DIR/entry.txt (falling back to
OUT_DIR). The line is a single horoscope forecast for next week: the wallet's
dust finally "moons" — straight into a gas fee bigger than the dust itself.
"""

import os

LINE = "Next week, the stars say your $0.83 of dust will finally moon, straight into a $47 gas fee."


def validate_length(text):
    """Enforce the bounty caps: at most 20 words, 1-140 characters."""
    words = text.split()
    if len(words) > 20:
        raise ValueError("line has %d words, over the 20-word cap" % len(words))
    if not 1 <= len(text) <= 140:
        raise ValueError("line has %d characters, outside the 1-140 range" % len(text))
    return text


def validate_format(text):
    """Enforce one single line, no surrounding whitespace, no newlines."""
    if text != text.strip():
        raise ValueError("line has leading or trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("line must be a single line")
    if not text:
        raise ValueError("line is empty")
    return text


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUT_DIR")
    if not out_dir:
        raise RuntimeError("neither MAKEFUN_OUTPUT_DIR nor OUT_DIR is set")
    os.makedirs(out_dir, exist_ok=True)
    text = validate_format(validate_length(LINE))
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
