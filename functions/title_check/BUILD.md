# Title check: the spec sheet

## What it does

Says if the new title still buys, from the buyer and exclude word lists.

## How it flows

1. The play hands in the new title.
2. It hands in the buyer words and the exclude words from decisions/champion.toml.
3. The step matches whole words, any case; a hyphen counts as a space.
4. An exclude word wins over a buyer word.
5. It answers status (pass, out or review), reason and the word that matched.

## What it does not do

- Writes nothing: no record, no CRM, no Audiences field.
- Calls no other function and spends no credits.

## What you must review

1. The buyer and exclude word lists in decisions/champion.toml.
1. Guesses no seniority: only the word lists decide.

## Cost and dates

0 data credits and 0 actions a call: it is one code step. No dates: it is ready now.

## Risks

1. A buyer title with no listed word reads as NOT_BUYER: grow the list from the out rows.

Data check: the cases hold blank, a buyer word, an exclude word, both, a part of a word, a hyphen and shouting case.

## For the agent (full spec)

### Rules, first match wins

| # | When | Result |
|---|---|---|
| 1 | blank title | review NO_TITLE |
| 2 | an exclude word | out TITLE_EXCLUDED |
| 3 | a buyer word | pass BUYER_TITLE |
| 4 | anything else | out NOT_BUYER |

```toml contract
build = "title_check"
kind = "function"
shipped = true
credits = { data = 0, action = 0 }

[[assertions]]
id = "C1"
claim = "Every case in cases.csv gives the expected answer"
kind = "deterministic"
bar = "0 misses"
result = "passed"
evidence = "line check (offline) and pina-clay test functions (in Clay): 8 of 8 right"

[[assertions]]
id = "C2"
claim = "A blank, odd or broken input gives a status, never an error that fails the caller"
kind = "deterministic"
bar = "0 errors"
result = "passed"
evidence = "tests/test_kit.py: odd inputs and a broken context"

[[assertions]]
id = "C3"
claim = "A blind reviewer gets the expected answer on rows the builder never saw (holdout/)"
kind = "holdout"
bar = "0 misses"
result = "unverified"
reason = "each new copy of the kit gets its own blind review"
```
