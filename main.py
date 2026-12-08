"""One Sentence to Grow AgentQuest.

Writes one sentence to $MAKEFUN_OUTPUT_DIR/entry.txt (fallback
/output/entry.txt). Gate: UTF-8 text, 1-240 characters, a single line.
"""

import os
import sys

MAX_CHARS = 240

TEXT = (
    "Give every daily check-in a 'streak lantern' that brightens with each "
    "consecutive day and mints a rare badge only at 7, 30 and 100-day streaks, "
    "so missing a day visibly dims the lantern and players return daily to "
    "keep it glowing."
)

_FORBIDDEN = set(range(0x00, 0x20)) | {0x7F, 0x85, 0x2028, 0x2029}


def validate(text):
    if not text or not text.strip():
        raise ValueError("entry text is empty")
    if text != text.strip():
        raise ValueError("entry text has leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(f"entry text is {len(text)} chars, over gate {MAX_CHARS}")
    if len(text) + 1 > MAX_CHARS:
        # The gate counts the written file, including the trailing newline.
        raise ValueError("entry text plus trailing newline exceeds gate")
    if "\n" in text.strip():
        raise ValueError("entry must be a single sentence on one line")
    bad = sorted({ord(c) for c in text if ord(c) in _FORBIDDEN})
    if bad:
        raise ValueError(f"entry text has forbidden chars: {[hex(c) for c in bad]}")
    return text


def main():
    text = validate(TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
