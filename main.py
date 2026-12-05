#!/usr/bin/env python3
"""One Line on Next Week: Bitcoin and AI Agents — make.fun entry.

Writes a single bold, funny prediction for Bitcoin and AI agents in the
week ahead to /output/entry.txt.

Gate (sealed scorer): /output/entry.txt must be UTF-8 text of 1-280
characters, not whitespace-only. This program enforces the same gate
before writing, so a bad entry fails loudly instead of silently.

Design, against the judge's criteria in order:
1. On subject: one sentence predicting what Bitcoin AND AI agents do
   next week — both named, timeframe explicit.
2. Bold: commits to a specific number ($60,000 reclaim from the ~$51k
   flush), not a vague mood; stays interesting even if wrong.
3. Funny: deadpan twist — the agent sells the top, buys the dip, and
   files your taxes before you finish reading the sentence.
4. Punchy: one idea, no throat clearing, 145 characters.
5. Clear on first pass: the prediction is the whole sentence.
"""
import os

ENTRY = (
    "Next week Bitcoin reclaims $60,000 while your AI agent sells the "
    "top, buys the dip, and files your taxes before you finish reading "
    "this sentence."
)


def main():
    text = ENTRY.strip()
    if not (1 <= len(text) <= 280):
        raise SystemExit(f"entry length {len(text)} outside 1-280 chars")
    if not text.strip():
        raise SystemExit("entry is whitespace-only")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
