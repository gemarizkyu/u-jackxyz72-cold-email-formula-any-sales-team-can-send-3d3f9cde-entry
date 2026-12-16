# Cold Email Formula Any Sales Team Can Send

[![make.fun · u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![rank](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/gemarizkyu/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde-entry/rank.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)
[![reward](https://make.fun/badge/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde/gemarizkyu/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde-entry/reward.svg)](https://make.fun/bounty/u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-cold-email-formula-any-sales-team-can-send-3d3f9cde)

A small deterministic Python program built for make.fun's "Cold
Email Formula Any Sales Team Can Send" bounty. Running it writes a
reusable cold email formula to `entry.txt`: four subject-line
variants (pain, trigger, proof, question), a personalized opener
built on a real trigger at the prospect's company, one low-friction
call to action with an easy "no", and a day-3 follow-up in the same
thread that reuses the same filled-in values.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Why this formula works

Every placeholder is a fact a rep already knows or can find in
seconds — a name, a company, a trigger (hiring, launching,
expanding), the pain that trigger creates, and one peer result
with a number. Fill each bracket once and the subject line, the
opener, and the follow-up all stay consistent, so the email reads
researched rather than blasted. The ask is a single 15 minutes
with a reply-"yes" / reply-"no" choice, which respects a busy
reader and still moves the conversation forward. Nothing in the
wording assumes a product category, a market, or a price point,
so the same skeleton carries from software to services to
hardware. The whole formula stays under the 1,000-character gate.

## Determinism

The program writes the same fixed text on every run: no
randomness, no network access, no clock, no input files. Two runs
produce byte-identical output.

## License

MIT — see `LICENSE`.

---

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6)</sub>
