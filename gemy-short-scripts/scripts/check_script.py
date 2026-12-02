#!/usr/bin/env python3
"""Check a Shorts script against the gemy-short-scripts pacing rules.

  python check_script.py draft.txt        check a draft
  python check_script.py --budget         print the word budget

Draft format: one segment per line, tagged HOOK:, PROMISE:, BODY: or PAYOFF:
(several BODY lines are fine). Lines starting with # are ignored.
"""
import argparse
import re
import sys

# Provisional values, keep in sync with the table in SKILL.md.
WPS = 2.5            # speaking rate, words per second
MIN_LEN, MAX_LEN = 25, 32
HOOK_MAX_WORDS = 5
HOOK_WINDOW = 3.0    # hook is delivered across seconds 0-3
PROMISE_END = 5.0    # promise lands by second 5
TOLERANCE = 0.5
PAYOFF_SECONDS = 6   # payoff + closing line at the end

TAGS = ("HOOK", "PROMISE", "BODY", "PAYOFF")


def count_words(text):
    """Whitespace-separated tokens that contain a letter or digit."""
    return sum(1 for t in text.split() if re.search(r"\w", t))


def parse(path):
    segs = {tag: [] for tag in TAGS}
    with open(path, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            tag, _, text = line.partition(":")
            tag = tag.strip().upper()
            if tag not in segs:
                sys.exit(f"Unknown tag {tag!r}. Use one of: {', '.join(TAGS)}")
            segs[tag].append(text.strip())
    return segs


def budget(wps, lengths):
    print(f"Speaking rate {wps} words/s, hook <= {HOOK_MAX_WORDS} words, promise 4-6 words")
    print(f"{'length':>7} {'total':>6} {'body':>5} {'payoff':>7}")
    for length in lengths:
        rest = round((length - PROMISE_END) * wps)
        payoff = round(PAYOFF_SECONDS * wps)
        first = HOOK_MAX_WORDS + round((PROMISE_END - HOOK_WINDOW) * wps)
        print(f"{length:>6}s {first + rest:>6} {rest - payoff:>5} {payoff:>7}")


def check(path, wps, min_len, max_len):
    segs = parse(path)
    words = {tag: sum(count_words(t) for t in segs[tag]) for tag in TAGS}

    hook_end = max(HOOK_WINDOW, words["HOOK"] / wps)
    promise_end = hook_end + words["PROMISE"] / wps
    total = promise_end + (words["BODY"] + words["PAYOFF"]) / wps

    spans = {
        "HOOK": (0, hook_end),
        "PROMISE": (hook_end, promise_end),
        "BODY": (promise_end, promise_end + words["BODY"] / wps),
        "PAYOFF": (total - words["PAYOFF"] / wps, total),
    }
    print(f"{'segment':<8} {'words':>5}   time")
    for tag in TAGS:
        start, end = spans[tag]
        print(f"{tag:<8} {words[tag]:>5}   {start:4.1f}s - {end:4.1f}s")
    print(f"{'TOTAL':<8} {sum(words.values()):>5}   {total:4.1f}s (target {min_len}-{max_len}s)")

    problems = []
    for tag in ("HOOK", "PROMISE", "PAYOFF"):
        if not words[tag]:
            problems.append(f"{tag} is missing")
    if words["HOOK"] > HOOK_MAX_WORDS:
        problems.append(f"hook has {words['HOOK']} words, max {HOOK_MAX_WORDS}")
    if words["PROMISE"] and promise_end > PROMISE_END + TOLERANCE:
        problems.append(f"promise ends at {promise_end:.1f}s, should land by {PROMISE_END:.0f}s")
    if total < min_len:
        problems.append(f"too short: {total:.1f}s, add about {round((min_len - total) * wps)} words")
    if total > max_len:
        problems.append(f"too long: {total:.1f}s, cut about {round((total - max_len) * wps)} words")

    print()
    if problems:
        print("Flags:")
        for p in problems:
            print(f"  - {p}")
        return 1
    print("All checks passed.")
    return 0


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("file", nargs="?")
    ap.add_argument("--budget", action="store_true")
    ap.add_argument("--wps", type=float, default=WPS)
    ap.add_argument("--min", type=float, default=MIN_LEN, dest="min_len")
    ap.add_argument("--max", type=float, default=MAX_LEN, dest="max_len")
    args = ap.parse_args()

    if args.budget:
        budget(args.wps, [args.min_len, (args.min_len + args.max_len) / 2, args.max_len])
        return 0
    if not args.file:
        ap.error("give a draft file or use --budget")
    return check(args.file, args.wps, args.min_len, args.max_len)


if __name__ == "__main__":
    sys.exit(main())
