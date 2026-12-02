"""The Alarm Clock's Funniest Excuse.

One original line, spoken by the alarm clock itself: the clock confesses
it hit snooze on itself, because even the thing whose whole job is waking
people up wants five more minutes. The joke turns the usual snooze
material around — the clock is not broken or lazy in the generic sense,
it used its own snooze button on itself.
"""

import os
from pathlib import Path

LINE = "I hit snooze on myself — even a clock needs five more minutes."

if __name__ == "__main__":
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE, encoding="utf-8")
