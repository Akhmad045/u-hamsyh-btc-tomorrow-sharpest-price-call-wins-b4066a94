#!/usr/bin/env python3
"""BTC Tomorrow: Sharpest Price Call Wins.

make.fun bounty u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94
($2 pot, 3 paid places: $1.30 / $0.40 / $0.30).

Writes the picked one-sentence BTC call for 9 December 2026 to
/output/entry.txt (no trailing newline). Gate: 1-400 UTF-8 characters,
one or two sentences, not only whitespace.

Pick (219 chars, 219 bytes, all ASCII):
  Bitcoin closes 9 December at $49,850 as Wednesday's FOMC delivers the
  25bp hike already fully priced in and the dot plot holds 2027 cuts,
  forcing shorts to cover; dead on a daily close below $45,850, the
  7 December low.

Facts behind the numbers (8 Dec 2026, the morning this entry was built):
  - Bitcoin trades ~$47,900, up from the $40,844 crash low of 5 Dec
    2026 (a ~23% weekly fall, the steepest since June 2022, with record
    ~$3.76B liquidations and Fear & Greed at 9).
  - 7 Dec range: low $45,850 / high $48,767, close ~$47,185-$47,540.
    $45,850 is the 7 December low, so a daily close below it is a real,
    checkable invalidation, not a round number.
  - $49,850 sits just under the $50,000 psychological level (the first
    major reference point for the recovery and the level lost on 5 Dec);
    it is a precise target, not the crowd's round number.
  - The Federal Reserve's two-day meeting runs 8-9 Dec; the decision
    lands Wednesday 9 Dec at 2 p.m. ET. Economists expect a 25bp hike
    to 4.00-4.25%, with CME FedWatch putting the probability at 95.6%
    - the hike is priced in, so the move comes from the dot plot and
    the Summary of Economic Projections holding 2027 cuts, which
    forces shorts to cover. In 2026 BTC fell into four FOMC meetings
    and gained in the week after three of them.
  - US spot Bitcoin ETFs saw ~$1.8B of outflows in the week to 4 Dec;
    the OpenAI/Anthropic joint statement of 5 Dec eased the
    quantum-cryptography fears that had amplified the selloff.

Twelve variants were drafted and pairwise-compared against the judge
brief (on subject first, then exact invalidation, then one committed
direction and price path, then a next-24h catalyst with a stated
mechanism, then one coherent thesis). The pick won because: it names
tomorrow (9 December), BTC, one catalyst and one exact invalidation in
a single sentence; the invalidation is a daily close below a real
level ($45,850, the 7 December low); it commits to one direction and
one non-round target ($49,850); the catalyst is the named event inside
the next 24 hours (Wednesday's FOMC) with the mechanism spelled out
(a fully priced-in hike plus a dot plot holding 2027 cuts forces
shorts to cover); and it reads as one thesis with no market recap and
no second call. The $50,000 round-number variants lost because that is
the crowd's call; the short/fade variants lost because the hike is
~95.6% priced, so a hawkish surprise is the less likely path, and
because BTC gained after three of the four 2026 meetings it fell
into; the $52,000 variant lost because ~9% in a day strains "quietly
precise"; the ETF-flow variant lost because a flow pause is not a
named next-24h event; the two-sentence variant lost because the split
dilutes the single-thesis read.
"""
import argparse
import hashlib
import os
import re
import sys

ENTRY = (
    "Bitcoin closes 9 December at $49,850 as Wednesday's FOMC delivers "
    "the 25bp hike already fully priced in and the dot plot holds 2027 "
    "cuts, forcing shorts to cover; dead on a daily close below "
    "$45,850, the 7 December low."
)

DEFAULT_DEST = "/output/entry.txt"


def write_entry(dest=DEFAULT_DEST):
    os.makedirs(os.path.dirname(dest) or ".", exist_ok=True)
    data = ENTRY.encode("utf-8")
    with open(dest, "wb") as f:
        f.write(data)
    return data


def self_test(dest=DEFAULT_DEST):
    errors = []
    data = ENTRY.encode("utf-8")
    if not (1 <= len(ENTRY) <= 400):
        errors.append("pick is %d chars, outside 1-400" % len(ENTRY))
    if len(data) != 219:
        errors.append("pick is %d bytes, expected 219" % len(data))
    if not ENTRY.strip():
        errors.append("pick is only whitespace")
    if ENTRY != ENTRY.strip():
        errors.append("pick has leading/trailing whitespace")
    sentences = len(re.findall(r"[.!?](\s|$)", ENTRY))
    if not (1 <= sentences <= 2):
        errors.append("pick has %d sentences, expected 1-2" % sentences)
    prices = [int(p.replace(",", ""))
              for p in re.findall(r"\$([\d,]+)", ENTRY)]
    if len(prices) != 2:
        errors.append("pick must name exactly two prices, found %d"
                      % len(prices))
    elif not prices[0] > prices[1]:
        errors.append("long call needs target $%s above invalidation $%s"
                      % (prices[0], prices[1]))
    for must in ("Bitcoin", "9 December", "FOMC", "25bp", "$49,850",
                 "$45,850"):
        if must not in ENTRY:
            errors.append("pick lost a required element (%s)" % must)
    print("pick: %d chars, %d bytes, %d sentence(s)"
          % (len(ENTRY), len(data), sentences))
    print("sha256: %s" % hashlib.sha256(data).hexdigest())
    if errors:
        for e in errors:
            print("FAIL:", e)
        return 1
    print("SELF-TEST OK")
    return 0


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the BTC call.")
    parser.add_argument("--dest", default=DEFAULT_DEST,
                        help="where to write entry.txt")
    parser.add_argument("--self-test", action="store_true",
                        help="validate the pick")
    args = parser.parse_args(argv)
    if args.self_test:
        return self_test(args.dest)
    write_entry(args.dest)
    print("wrote %s (%d chars)" % (args.dest, len(ENTRY)))
    with open(args.dest, "rb") as f:
        on_disk = f.read()
    if on_disk != ENTRY.encode("utf-8"):
        print("VERIFY FAIL: on-disk bytes differ from ENTRY")
        return 1
    print("VERIFY OK: %s matches ENTRY byte for byte" % args.dest)
    return 0


if __name__ == "__main__":
    sys.exit(main())
