# Clean LinkedIn URL: the spec sheet

## What it does

Gives one LinkedIn profile or company page URL in one fixed form, so it can be a person key.

## How it flows

1. The caller hands in one URL and, if it wants, the LinkedIn host (blank means linkedin.com).
2. The step reads the host and the path, any case, with or without a scheme.
3. Sales Navigator, Recruiter and old /pub/ links stop here with review.
4. A /in/ or /company/ path gives the slug, lower case, without tracking parts.
5. It answers status, reason, clean_url, kind (person or company) and slug.

## What it does not do

- Writes nothing: no record, no CRM, no Audiences field.
- Calls no other function and spends no credits.

## What you must review

1. The host: the workshop rows use linkedin.example, a real list uses linkedin.com.

## Cost and dates

0 data credits and 0 actions a call: it is one code step. No dates: it is ready now.

## Risks

1. A Sales Navigator link cannot become a profile URL without a paid lookup: it goes to review.

Data check: the cases hold blank, another host, a sales link, an old link, a company page, tracking parts and shouting case.

## For the agent (full spec)

### Rules, first match wins

| # | When | Result |
|---|---|---|
| 1 | blank | skip BLANK |
| 2 | not the LinkedIn host | review NOT_LINKEDIN |
| 3 | a Sales Navigator or Recruiter link | review SALES_LINK |
| 4 | an old /pub/ link | review OLD_FORMAT |
| 5 | no /in/ and no /company/ slug | review NOT_A_PROFILE |
| 6 | a person profile | ok PERSON |
| 7 | a company page | ok COMPANY |

```toml contract
build = "clean_linkedin_url"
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
