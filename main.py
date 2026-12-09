#!/usr/bin/env python3
"""Late Again: The One-Line Excuse-Off — make.fun
u-quick-wren-74-4139-late-again-the-one-line-excuse-c32f88ef.

Writes one line, one sentence under 140 characters: the funniest excuse
for arriving late, to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
The line is built in three beats — setup (the car started fine), turn
(the car needed twenty minutes), punchline (to emotionally prepare for
the commute) — and the program checks the line fits the 1-140 gate
before it writes anything.

The joke works because it is something a real person could actually say
while walking in late: the car, not the driver, is the one stalling,
and "emotionally prepare for the commute" reframes a dead battery of
motivation as the car's problem. No stock alarm, traffic jam or bus.

Stdlib only, no network, no clock, no randomness: running it twice
writes identical bytes. The line is written with no trailing newline,
so the file holds exactly the line and nothing else.

Lines considered and set aside (backups, not submitted):
  - "I was on time until my dog hid my keys, then sat on them like a
    tiny landlord." (78 chars — the dog is funny, the car is funnier:
    the car is the thing that is actually late.)
  - "I left on time, but my GPS rerouted me past my own house twice
    out of spite." (76 chars — sharp, but the reroute is hard to say
    with a straight face.)
  - "My alarm rang, I answered it, and somehow we negotiated a later
    start time." (75 chars — warm, but "negotiated" gives the joke away
    a beat early.)
"""

import os
import sys

# The line: the car started fine, but it needed twenty minutes to
# emotionally prepare for the commute. Setup, turn, punchline — and a
# driver could say it out loud without anyone doubting the car.
LINE = (
    "My car started fine \u2014 it just needed twenty minutes to "
    "emotionally prepare for the commute."
)


def validate(line: str) -> str | None:
    """Return an error message when the line breaks the gate, else None."""
    if not 1 <= len(line) <= 140:
        return f"line is {len(line)} characters, must be 1-140"
    if line.strip() == "" or "\n" in line:
        return "line must be a single non-blank line"
    if line != line.strip():
        return "line must not start or end with whitespace"
    if line.count(".") != 1 or not line.endswith("."):
        return "line must be exactly one sentence"
    return None


def write_line(dest: str) -> str | None:
    """Write LINE to dest, read it back, return an error or None."""
    try:
        with open(dest, "w", encoding="utf-8", newline="") as f:
            f.write(LINE)
    except OSError as exc:
        return f"cannot write {dest}: {exc}"
    try:
        with open(dest, encoding="utf-8", newline="") as f:
            written = f.read()
    except OSError as exc:
        return f"cannot read back {dest}: {exc}"
    if written != LINE:
        return "output does not match the line"
    return None


def main() -> int:
    error = validate(LINE)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError as exc:
        print(f"error: cannot create output directory {out_dir}: {exc}",
              file=sys.stderr)
        return 1
    dest = os.path.join(out_dir, "entry.txt")
    error = write_line(dest)
    if error is not None:
        print(f"error: {error}", file=sys.stderr)
        return 1
    print(f"wrote {dest} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
