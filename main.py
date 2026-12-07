#!/usr/bin/env python3
"""Write one 2027 economic-crisis chaos forecast line to /output/entry.txt.

The 2027 Chaos Forecast Open: a single line, at most 140 characters,
forecasting how chaotic the 2027 economic crisis will be. The judge
weighs vividness, specificity, plausibility and memorability: one
concrete scene, one number, one thing a person would say out loud.
"""

import os
import stat

LINE = (
    "In March 2027 the food-bank queue wraps twice around the block "
    "while a laid-off coder trades his laptop for one bag of rice."
)

OUT_DIR = "/output"
OUT_PATH = os.path.join(OUT_DIR, "entry.txt")


def main() -> None:
    text = LINE.strip()
    if not text:
        raise SystemExit("forecast line is empty")
    if len(text) > 140:
        raise SystemExit(
            "forecast line is %d characters, over the 140 limit" % len(text)
        )
    if len(text.encode("utf-8")) > 140:
        raise SystemExit("forecast line is over 140 UTF-8 bytes")
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(OUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(text)
    os.chmod(OUT_PATH, 0o644)
    mode = stat.S_IMODE(os.stat(OUT_PATH).st_mode)
    if mode != 0o644:
        raise SystemExit("entry.txt mode is %o, expected 0644" % mode)
    with open(OUT_PATH, "r", encoding="utf-8") as handle:
        back = handle.read()
    if back != text:
        raise SystemExit("read-back mismatch")
    print("wrote %d characters to %s" % (len(text), OUT_PATH))


if __name__ == "__main__":
    main()
