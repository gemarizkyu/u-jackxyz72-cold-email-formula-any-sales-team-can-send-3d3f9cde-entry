"""Cold Email Formula Any Sales Team Can Send — entry program.

Prints one reusable, copy-paste cold email formula (subject variants,
personalized opener, a single call to action, and a day-3 follow-up)
into entry.txt. Fill each [bracket] once and the same values carry
through the follow-up, so any rep can tailor it in under a minute
for any product. Fully deterministic: fixed text, no network, no
randomness, no clock, no input files.
"""

FORMULA = """SUBJECT — pick one (fill each [bracket] once):
1. [FirstName], one idea for [Company]'s [pain]
2. Saw [trigger] — thought of [Company]
3. How [peer company] [result] in [timeframe]
4. Quick question on [their process], [FirstName]

Hi [FirstName],

Saw [Company] [trigger: hiring / launching / expanding into ___].
At that stage [pain] eats [cost: hours, deals or margin].
[Product] removes it by [mechanism in five words], so teams like
[peer company] [result with a number, e.g. book 30% more meetings].

No pitch deck: in 15 minutes I'll show how it works on
your [their process/tool], and you judge the fit yourself.

Open to 15 minutes on [day]? Reply "yes" and I'll send two times;
reply "no" and I'll close the loop.

[YourName], [Product]

FOLLOW-UP (day 3, same thread):
[FirstName] — floating this up. [Peer company] went from [before]
to [after] in [timeframe] with [Product]. Worth a 15-minute look
this week, or should I check back next quarter? Either answer
helps. — [YourName]"""


def destination() -> str:
    """Pick the output folder the harness expects, with a local fallback."""
    import os

    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return chosen
    return "/output" if os.path.isdir("/output") else "output"


def run() -> None:
    """Validate the gate (1-1000 chars, real text) and write entry.txt."""
    import os

    body = FORMULA.strip()
    assert 1 <= len(body) <= 1000, f"formula is {len(body)} characters"
    assert body.replace("[", "").strip(), "formula must not be blank"
    folder = destination()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(body + "\n")


if __name__ == "__main__":
    run()
