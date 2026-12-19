"""Two-hours-late excuse entry: writes entry.txt for the make.fun judge.

Lever: one concrete household cause plus stakes. The neighbours negotiate
with unionized alarms and snooze treaties; this text names the toddler, the
rice cooker the phone rang inside at 9:10, and the donuts arriving for the
9:30, so it reads like a flustered message a boss could actually receive.
Ten candidate excuses were self-judged in both orders; this one won on
ridiculous-but-believable detail and recognisable oversleep panic.
"""

import os
from pathlib import Path

ENTRY = (
    "Sorry, boss — my toddler hid my phone in the rice cooker, "
    "it rang at 9:10, and I'm bringing donuts for the 9:30."
)
CAP = 180


def main() -> None:
    assert 1 <= len(ENTRY) <= CAP, f"entry is {len(ENTRY)} chars, gate is 1-{CAP}"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")
    print(f"wrote {len(ENTRY)} chars to {out_dir / 'entry.txt'}")


if __name__ == "__main__":
    main()
