"""Late-for-work excuse entry for make.fun.

Writes one line to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output):
a pigeon stole the speaker's tie and is now running the 9 a.m. meeting
better than the speaker ever did. The gate accepts 1-120 characters.
"""

import os

LINE = (
    "Sorry I'm late \u2014 a pigeon flew in, stole my tie, and is now "
    "running my 9 a.m. meeting better than I ever did."
)


def main():
    text = LINE.strip()
    if not text or len(text) > 120:
        raise SystemExit(f"entry must be 1-120 characters, got {len(text)}")
    # The gate reads exactly one line: no newline may hide inside it,
    # and a single trailing full stop keeps it one sentence.
    if "\n" in text or "\r" in text:
        raise SystemExit("entry must be a single line")
    if not text.endswith("."):
        raise SystemExit("entry must end with a full stop")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
