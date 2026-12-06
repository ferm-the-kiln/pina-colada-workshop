# decisions/

The one home for client values. Code reads them through `decision_value` in `plugins/pina-colada/lib/pinakit.py`; the play's `settings.toml` names which ones. When this folder and any other file disagree, this folder wins.

All values here belong to Tallywise, a made-up company (`COMPANY.md`).

Every value comes from a call in `sources/calls/`: the discovery call (2026-10-07: who Tallywise is and
what it watches), the kickoff (2026-10-14: the rules) and a weekly call (2026-12-03: it settles Italy; that change is not landed in
`routing.toml` yet, see "How a change lands" below). The calls are the inputs; these rulings are what the spec sheet reads. Read a ruling's `source` to see the
words it came from.

## Files

| File | What it rules |
|---|---|
| `company.toml` | What Tallywise watches: its own champions, for one signal, a job change, and how fast the owner must know |
| `champion.toml` | What a champion is, and the title rules for the new job |
| `mover.toml` | What counts as a real move: side roles, the 12 month old move rule, the confidence floor |
| `icp.toml` | ICP fit of the new company: size, regions, excluded industries |
| `routing.toml` | Who owns a mover, by country of the new company |
| `handoff.toml` | What the play writes and the message to the owner |

## Status words

| Status | Meaning | Does the reader return it? |
|---|---|---|
| `draft` | Said, not settled. Needs `waiting_on`: who must answer | No. The reader stops with an error: settle it first |
| `final` | Settled by the client, with a quote | Yes |
| `superseded` | Replaced. Needs `superseded_by`: the id that replaced it | No, never |

A key with no ruling at all stops the reader with an error too. A missing value is a question for the client, not a guess.

At most one ruling per key is `final`. Two finals for one key is an error.

## A ruling entry

Each file is a list of `[[rulings]]`. Every entry has these fields:

```toml
[[rulings]]
id = "icp-min-employees-v2"         # unique across the folder; never reused
rule = "The new company has 200 or more employees."
key = "min_employees"               # what the code asks for
value = 200
status = "final"                    # draft, final or superseded
who = "Elena Sanz, Head of Sales"   # who made the call
date = "2026-10-14"
source = "Kickoff call [09:58]: \"Actually make it 200.\""
```

Plus `waiting_on` on a `draft`, and `superseded_by` on a `superseded` entry.

`source` holds the exact quotes, each under 30 words and each with its timestamp, from a file in `sources/calls/`. Quote the transcript, never the AI summary.

## How a change lands

1. Find the quote in the transcript.
2. Add a new ruling with a new id. Never edit the value of a `final` entry in place.
3. Set the old entry to `superseded` and point `superseded_by` at the new id.
4. When the change moves a golden answer, update `golden/expected.csv` and say why in its `why` column.
5. Run `bin/check`. It reads every ruling the play uses and scores the golden rows.
6. If the play is already in Clay, run `pina-clay update --only champion --workspace <id>`: the settings
   step in Clay changes only when the play is made again.
