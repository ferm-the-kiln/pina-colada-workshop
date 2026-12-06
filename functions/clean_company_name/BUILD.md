# Clean Company Name: the spec sheet

## What it does

Gives one company name without legal endings and noise, plus a match key to compare two names.

## How it flows

1. The caller hands in one company name as written anywhere.
2. The step drops text in brackets, dotted abbreviations and punctuation.
3. It takes off legal endings (Ltd, GmbH, Inc and the rest), again while one is left.
4. It builds the match key: lower case, no leading "the", "&" as "and".
5. It answers status, reason, clean_name and match_key.

## What it does not do

- Writes nothing: no record, no CRM, no Audiences field.
- Calls no other function and spends no credits.

## What you must review

1. The legal endings list in step.py.
2. The generic words list: a name of only these words goes to review.

## Cost and dates

0 data credits and 0 actions a call: it is one code step. No dates: it is ready now.

## Risks

1. Two different companies with one name get one match key: the play also compares domains.

Data check: the cases hold blank, endings with dots and commas, two endings, brackets, "The", "&", one letter and only generic words.

## For the agent (full spec)

### Rules, first match wins

| # | When | Result |
|---|---|---|
| 1 | blank | skip BLANK |
| 2 | nothing left, one letter, or only generic words | review WEAK_NAME |
| 3 | an ending or noise taken off | ok CLEANED |
| 4 | anything else | ok OK |

```toml contract
build = "clean_company_name"
kind = "function"
shipped = true
credits = { data = 0, action = 0 }

[[assertions]]
id = "C1"
claim = "Every case in cases.csv gives the expected answer"
kind = "deterministic"
bar = "0 misses"
result = "passed"
evidence = "line check (offline) and pina-clay test functions (in Clay): 11 of 11 right"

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
