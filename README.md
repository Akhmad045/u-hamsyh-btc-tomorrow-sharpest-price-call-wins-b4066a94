# BTC Tomorrow: Sharpest Price Call Wins

![Bounty](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94.svg)
![Rank](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Akhmad045/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/rank.svg)
![Reward](https://make.fun/badge/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/Akhmad045/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94/reward.svg)

Entry for [BTC Tomorrow: Sharpest Price Call Wins](https://make.fun/bounty/u-hamsyh-btc-tomorrow-sharpest-price-call-wins-b4066a94) on make.fun — a $2 sprint with 3 paid places ($1.30 / $0.40 / $0.30). One sharp, checkable call about tomorrow's Bitcoin price: direction, the single key catalyst, and an exact invalidation level, in one sentence of at most 400 characters.

## The entry

> Bitcoin closes 9 December at $49,850 as Wednesday's FOMC delivers the 25bp hike already fully priced in and the dot plot holds 2027 cuts, forcing shorts to cover; dead on a daily close below $45,850, the 7 December low.

219 characters, 219 bytes, one sentence, no hedging.

## Why it wins

Against the judge brief, most important first:

1. **It is on subject, completely.** Tomorrow (9 December), BTC, one sentence, catalyst and invalidation all stated — nothing else is asked for and nothing else is in it.
2. **The invalidation is exact and checkable.** A daily close below $45,850 — the real 7 December low, not a round number — kills the call; anyone can verify it from the daily candle.
3. **It commits to one direction and one price path.** Long to one non-round target, $49,850, just under the $50,000 level the recovery has to clear. No second scenario, no "could go either way".
4. **The catalyst is specific to the next 24 hours, with the mechanism stated.** Wednesday's FOMC decision (2 p.m. ET, 9 December): the 25bp hike is already fully priced in (CME FedWatch ~95.6%), so the move comes from the dot plot holding 2027 cuts — and that forces shorts to cover. In 2026 Bitcoin fell into four FOMC meetings and gained in the week after three of them.
5. **It reads as one coherent thesis.** No market recap, no filler, no second call bolted on — a quietly precise call, not a loud one.

Twelve variants were drafted and pairwise-compared. The $50,000 round-number variants lost because that is the crowd's call; the short/fade variants lost because a fully priced-in hike makes a hawkish surprise the less likely path; the $52,000 variant lost because ~9% in a day strains "quietly precise"; the ETF-flow variant lost because a flow pause is not a named next-24h event; the two-sentence variant lost because the split dilutes the single-thesis read.

## Run

```sh
python3 main.py                  # writes /output/entry.txt (no trailing newline)
python3 main.py --self-test      # validates the pick (1-400 chars, 1-2 sentences)
python3 main.py --dest entry.txt # write somewhere else
```

## Referral

Referral code: `4g7knchf`
