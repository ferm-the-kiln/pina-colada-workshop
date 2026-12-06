# Move check: the spec sheet

## What it does

Says if one job change is a real, recent move to another company.

## How it flows

1. The play hands in the clean domains and name keys of the old and new company.
2. It hands in the new title, the old job end date, the start date and the confidence.
3. It hands in the rule values from decisions/mover.toml.
4. The step compares the companies by domain, or by name key when a domain is missing.
5. It checks a side role, the start date age and the confidence, in that order.
6. It answers status (pass, out or review), reason and detail.

## What it does not do

- Writes nothing: no record, no CRM, no Audiences field.
- Calls no other function and spends no credits.

## What you must review

1. The three rule values in decisions/mover.toml: side role words, 12 months, confidence 90.
1. Cleans nothing itself: the play cleans first, with the clean functions.

## Cost and dates

0 data credits and 0 actions a call: it is one code step. The run date (as_of) comes from the play settings.

## Risks

1. A missing end date with a side role word in the title reads as a side role: a real move with no end date and an advisor title goes out.

Data check: the cases hold same domain, same name, no key, side role, ended side role, blank and month name dates, the 12 month edge, one day older, low, blank and floor confidence.

## For the agent (full spec)

### Rules, first match wins

| # | When | Result |
|---|---|---|
| 1 | no new domain and no new name key | review NO_NEW_COMPANY |
| 2 | same domain, or same name key when a domain is missing | out NO_MOVE |
| 3 | a domain missing and a name key missing | review NO_COMPANY_KEY |
| 4 | side role word, old job not ended | out SIDE_ROLE |
| 5 | start date blank or unreadable | review NO_START_DATE |
| 6 | start older than max_move_age_months (a setting that is not 1 to 120 gives review BAD_SETTING) | out OLD_MOVE |
| 7 | confidence blank, not a number from 0 to 100, or under the floor | review LOW_CONFIDENCE |
| 8 | anything else | pass MOVED |

```toml contract
build = "move_check"
kind = "function"
shipped = true
credits = { data = 0, action = 0 }

[[assertions]]
id = "C1"
claim = "Every case in cases.csv gives the expected answer"
kind = "deterministic"
bar = "0 misses"
result = "passed"
evidence = "line check (offline) and pina-clay test functions (in Clay): 17 of 17 right"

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
