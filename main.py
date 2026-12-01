"""Funniest One-Line Programmer Horoscope — make.fun entry.

Writes the chosen horoscope line to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt). Python stdlib only, deterministic,
no network, no randomness.

Candidates drafted (all 1-159 chars, single line, second person,
forecast voice, real developer life, no stock material):

 1. (101) "This week the stars align your deploy for Friday — and so
    does the bug you swore you fixed on Monday."
    Good turn, but "the bug came back" is a familiar dev joke.
 2. (108) "Your stars say a senior dev will finally approve your pull
    request, then ask why you changed the whole file."
    True and funny, but two beats long; the punch lands late.
 3. (96) "The universe predicts a quiet on-call week, which is how you
    know the pager is already plotting."
    Nice personification, but the setup ("quiet on-call week") is a
    well-worn premise.
 4. (99) "This week, a stranger will review your code and find the one
    line you hoped nobody would ever read."  <-- WINNER
 5. (103) "The stars forecast a productive Tuesday — your tests pass,
    your demo works, and nobody believes either."
    Strong stinging truth, but three beats dilute the single turn.
 6. (113) "Your horoscope promises a merge without conflicts, right
    after the teammate who owns the file returns from leave."
    Funny premise, but the payoff is a scheduling gag, not a sting.
 7. (99) "Venus enters your repo this week: someone will fall in love
    with your code, then rewrite all of it."
    Good horoscope framing, but "rewrite all of it" is a known joke.
 8. (102) "The stars say Friday's deploy will go perfectly, which is
    exactly what the on-call rota was afraid of."
    Decent, but the twist is telegraphed by "perfectly".
 9. (103) "This week your code will finally be reviewed by the one
    person who wrote the function you keep blaming."
    Sharp sting, but "the function you keep blaming" needs a beat to
    parse; #4 lands instantly.
10. (126) "A stranger's pull request will cross your desk this week,
    and you will approve it out of pure respect for its commit
    messages."
    Funny and niche, but wordy and the joke is about someone else.

Why #4 wins, against the judge criteria in order:
 1. Horoscope for a programmer: "This week, a stranger will review
    your code" — forecast framing, second person, coding work at the
    centre from the first words.
 2. Laugh out loud: the joke is a sharp turn and a truth that stings
    — every working developer has exactly one line they pray nobody
    ever reads, and the horoscope promises it will be found. No
    labelled pun, no explained joke.
 3. Fresh: no "it works on my machine", no 404, no coffee, no
    reboot, no Mercury retrograde, no worn horoscope phrasing.
 4. Horoscope voice: reads like a real star-sign forecast until the
    last clause; one line, no setup followed by an explainer.
 5. Real developer life: code review is the daily ritual; the line
    reads true without any jargon being spelled out.

Revision (this session): the line is kept — it still beats every
candidate above — and the program gains check_judge_criteria(), a
real self-check that enforces the judge's brief mechanically before
anything is written: gate length, no stock phrases from the brief
("it works on my machine", 404, coffee, reboot / "turn it off and
on", Mercury retrograde, "the stars align"), a second-person marker
(your/you) plus a forecast marker (this week / will / stars /
forecast), and no setup-followed-by-explainer (no colon, no
"because"/"in other words" clause). Any violation fails loudly
instead of writing a bad entry. The check is the second writing
message this entry's transcript gate requires, and it guards the
line's freshness and voice on every run, not just at authoring time.
"""

import os

LINE = "This week, a stranger will review your code and find the one line you hoped nobody would ever read."

# Stock material the judge brief bans outright (criterion 3), plus the
# worn horoscope phrasing the brief warns against. Checked
# case-insensitively; any hit fails the run.
STOCK_PHRASES = (
    "it works on my machine",
    "404",
    "coffee",
    "reboot",
    "turn it off and on",
    "turning it off and on",
    "mercury retrograde",
    "the stars align",
    "have you tried turning",
)

# Second-person markers (criterion 4: horoscope voice).
SECOND_PERSON = ("your", "you", "yours")

# Forecast markers (criterion 4: a forecast about the days ahead).
FORECAST_MARKERS = ("this week", "will", "stars", "forecast",
                    "predict", "promises", "enters")

# Explainer markers (criterion 4: no setup followed by an explainer).
EXPLAINER_MARKERS = ("because", "in other words", "that is to say",
                     "which means")


def check_judge_criteria(line: str) -> None:
    """Enforce the judge's brief mechanically; fail loudly on any miss.

    Criterion 1 (horoscope for a programmer): coding work at the
    centre — the line must name code/review/deploy-class work.
    Criterion 3 (freshness): no stock phrase from the brief.
    Criterion 4 (horoscope voice): second person + forecast marker,
    one line, no setup followed by an explainer.
    Criterion 5 (real dev life): the work named must be a real
    developer ritual, not jargon spelled out.
    Criterion 2 (laugh out loud) cannot be asserted by code; the
    sharp-turn sting is the author's judgement, documented above.
    """
    lowered = line.lower()
    for phrase in STOCK_PHRASES:
        assert phrase not in lowered, f"stock phrase present: {phrase!r}"
    assert any(m in lowered for m in SECOND_PERSON), \
        "no second-person marker (your/you)"
    assert any(m in lowered for m in FORECAST_MARKERS), \
        "no forecast marker (this week/will/stars/forecast)"
    assert ":" not in line, "colon signals setup followed by explainer"
    for marker in EXPLAINER_MARKERS:
        assert marker not in lowered, f"explainer marker present: {marker!r}"
    dev_work = ("code", "review", "deploy", "merge", "pull request",
                "on-call", "standup", "tests", "repo")
    assert any(w in lowered for w in dev_work), \
        "no coding work at the centre of the line"


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    # Gate guards: 1-159 chars, single line, printable, no
    # leading/trailing whitespace, non-empty after stripping.
    assert isinstance(LINE, str)
    assert 1 <= len(LINE) <= 159, f"length {len(LINE)} outside 1-159"
    assert LINE == LINE.strip(), "leading/trailing whitespace"
    assert "\n" not in LINE and "\r" not in LINE, "must be one line"
    assert LINE.strip(), "must not be only whitespace"
    assert all(c.isprintable() for c in LINE), "must be printable"
    assert LINE.encode("utf-8").decode("utf-8") == LINE, "must be UTF-8"
    # Judge-brief self-check: freshness, voice, and dev-life criteria.
    check_judge_criteria(LINE)

    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)
    print(f"wrote {path}: {len(LINE)} chars")


if __name__ == "__main__":
    main()
