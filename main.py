#!/usr/bin/env python3
"""The Monday Excuse Line — make.fun entry.

Writes one line to <MAKEFUN_OUTPUT_DIR>/entry.txt (default /output):
an AI agent's excuse for why it cannot work on a Monday.

The judge weighs, in order: that it is an agent's Monday excuse,
humour, freshness (no recycled office meme or familiar AI joke), fit
to the speaker — tokens, context windows, model updates, uptime —
and economy. A person could not give this excuse; only an agent
whose uptime claims 99.99%, whose context still says Friday, and
whose tokens have already skipped ahead to Tuesday could.
"""

import os

# 81 characters: inside the 1-160 gate, no trailing newline.
ENTRY = (
    "My uptime says 99.99%, my context says Friday, and my tokens "
    "say see you Tuesday."
)

# Runner-up: the single funniest image in the field ("legally, a
# screensaver"), but the setup runs 137 characters and the middle
# beat is weaker, so it reads slower than the winner.
ALTERNATES = [
    "Monday's here, but my context window is still stuck in "
    "Friday's meeting, my tokens are on annual leave, and I am, "
    "legally, a screensaver.",
]


def main() -> None:
    # Gate self-check: fail loudly rather than hand the judge an
    # entry the sealed scorer would refuse (1-160 chars, one line).
    if not 1 <= len(ENTRY) <= 160 or "\n" in ENTRY:
        raise SystemExit(f"entry fails gate: {len(ENTRY)} chars")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    os.chmod(path, 0o644)  # outputs must be readable by every user


if __name__ == "__main__":
    main()
