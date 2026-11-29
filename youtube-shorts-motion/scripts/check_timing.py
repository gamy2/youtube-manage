"""Check a 30 fps Short's final-timeline source-picture ledger."""

import json
import sys
from pathlib import Path


def check(ledger):
    total = ledger["total_frames"]
    if type(total) is not int or not 930 <= total <= 1110:
        raise ValueError("Expected 930 to 1110 output frames at 30 fps.")
    intervals = ledger["source_picture"]
    if not isinstance(intervals, list):
        raise ValueError("source_picture must be an array of frame pairs.")
    for pair in intervals:
        if not isinstance(pair, list) or len(pair) != 2:
            raise ValueError("Expected a [start, end] frame pair.")
        start, end = pair
        if any(type(frame) is not int for frame in pair) or not 0 <= start < end <= total:
            raise ValueError(f"Invalid frame range: {pair}")
    covered = previous_end = 0
    for start, end in sorted(intervals):
        covered += max(0, end - max(start, previous_end))
        previous_end = max(previous_end, end)
    if covered > 300:
        raise ValueError(f"Source picture uses {covered} frames; maximum is 300.")
    return total, covered


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit("Usage: python check_timing.py ledger.json")
    try:
        ledger = json.loads(Path(sys.argv[1]).read_text(encoding="utf-8-sig"))
        total, covered = check(ledger)
    except (KeyError, TypeError, ValueError, OSError) as error:
        sys.exit(str(error))
    print(f"Total {total / 30:.3f}s | Source picture {covered / 30:.3f}s")
