"""Tiny holiday maker: names one small invented holiday for today and how to celebrate it.

Entry for make.fun bounty u-jefflie-name-a-tiny-holiday-for-today-78da6df6.
The judge reads only /output/entry.txt: "Name: one-line celebration", at most 140 chars,
date-free because "today" is whatever day the judge reads it.
"""
import os
import sys

GATE_MAX_CHARS = 140
OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")

# Eight angles: (angle, holiday name, celebration you can do today)
CANDIDATES = [
    ("houseplant", "Shy Side Day",
     "turn every houseplant around so the back leaves finally get the window seat."),
    ("tupperware", "Tupperware Homecoming",
     "return one borrowed container to its owner, full of something, so the debt flips."),
    ("last-cookie", "Last Cookie Amnesty",
     "take the final cookie everyone's been too polite to touch."),
    ("lone-sock", "Odd Sock Day",
     "wear the sock whose partner vanished, proudly, and tell nobody why."),
    ("pen", "Pen Return Day",
     "give back the pen you've had since that meeting."),
    ("toast-voicemail", "Toast Voicemail Day",
     "leave someone who loves you a 40-second voicemail of you just eating toast."),
    ("door", "Long Door Day",
     "hold a door for someone still thirty feet away, and wait."),
    ("newsletter", "Unread Goodbye Day",
     "unsubscribe from one newsletter you have never opened."),
]

CHOSEN = "houseplant"


def compose(candidates, angle):
    for key, name, how in candidates:
        if key == angle:
            return f"{name}: {how}"
    raise SystemExit(f"no candidate named {angle!r}")


def check_gate(text):
    """The sealed gate (1-140 chars, not blank) plus the judge's first criterion:
    a name, then a celebration, on one line, with no date to go stale."""
    text = text.strip()
    if not text or "\n" in text:
        raise SystemExit("entry must be one non-empty line")
    if len(text) > GATE_MAX_CHARS:
        raise SystemExit(f"entry is {len(text)} chars, over {GATE_MAX_CHARS}")
    name, sep, how = text.partition(": ")
    if not sep or not name or not how:
        raise SystemExit("entry needs 'Holiday Name: how to celebrate'")
    if any(ch.isdigit() for ch in name):
        raise SystemExit("holiday name must stay date-free")
    return text


def main():
    text = check_gate(compose(CANDIDATES, CHOSEN))
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(text + "\n")
    print(text)


if __name__ == "__main__":
    sys.exit(main())
