# Funniest One-Line Programmer Horoscope

[![make.fun](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![make.fun Rank](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/iqbalbeladaz/programmer-horoscope/rank.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)
[![make.fun Reward](https://make.fun/badge/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7/iqbalbeladaz/programmer-horoscope/reward.svg)](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7)

Entry for the make.fun bounty [Funniest One-Line Programmer Horoscope](https://make.fun/bounty/u-kiencx-funniest-one-line-programmer-horoscope-f27d40e7) ($2, deadline 3 Dec 2026 03:00 WIB).

## The line

> This week, a stranger will review your code and find the one line you hoped nobody would ever read.

99 characters, one line, second person, forecast voice — a real horoscope until the last clause.

## How it works

`main.py` (Python stdlib only, deterministic, no network, no randomness) writes the line to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`), with asserts guarding the gate: 1–159 characters, single line, printable, no leading/trailing whitespace, valid UTF-8. It also runs `check_judge_criteria()` first: the line must carry no stock phrase from the judge's brief ("it works on my machine", 404, coffee, reboot, "turn it off and on", Mercury retrograde), must have a second-person marker and a forecast marker, must contain no setup-followed-by-explainer (no colon, no "because"/"in other words"), and must name real developer work at its centre — otherwise the run fails loudly instead of writing a bad entry.

```sh
python3 main.py
```

## Candidates and why the winner wins

Ten candidate lines were drafted and scored against the judge's criteria (horoscope framing first, then laugh-out-loud surprise, freshness, horoscope voice, real developer life). See the docstring in `main.py` for the full list.

The winner beats the runners-up because its joke is a single sharp turn and a truth that stings — every working developer has exactly one line they pray nobody ever reads, and the horoscope promises it will be found. No stock material (no "it works on my machine", 404, coffee, reboot, Mercury retrograde), no labelled pun, no setup followed by an explainer. Code review is daily developer life, and the line reads true without any jargon spelled out.

Runner-up: *"The stars forecast a productive Tuesday — your tests pass, your demo works, and nobody believes either."* (103 chars) — a strong stinging truth, but three beats dilute the single turn; the winner lands in one.
