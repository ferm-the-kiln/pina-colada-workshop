# Clean Domain: the spec sheet

## What it does

Gives the root domain of one website, domain or email value, so two records of one company match.

## How it flows

1. The caller hands in one value: a website, a bare domain or an email.
2. The step takes the host out of the value (no scheme, www, path, port or query).
3. A consumer mail host or a shared host stops here with skip or review.
4. A government host is kept whole; any other host is cut to its root domain.
5. It answers status, reason, clean_domain and kind (website or email).

## What it does not do

- Writes nothing: no record, no CRM, no Audiences field.
- Calls no other function and spends no credits.

## What you must review

1. The consumer mail and shared host lists in step.py: add the ones your market uses.
2. The two label endings list (co.uk and the rest).

## Cost and dates

0 data credits and 0 actions a call: it is one code step. No dates: it is ready now.

## Risks

1. A new country ending not in the list cuts one label too many.

Data check: the cases hold blank, shouting URLs, ports, emails, subdomains, two label endings, a government host, a shared host and junk.

## For the agent (full spec)

### Rules, first match wins

| # | When | Result |
|---|---|---|
| 1 | blank | skip BLANK |
| 2 | consumer mail host, email or bare | skip CONSUMER_MAIL |
| 3 | not a host name (an IP address is not one) | review NOT_A_DOMAIN |
| 4 | a shared host | review SHARED_HOST |
| 5 | a government host | ok GOV_KEPT |
| 6 | a subdomain | ok SUBDOMAIN_CUT |
| 7 | anything else | ok OK |

```toml contract
build = "clean_domain"
kind = "function"
shipped = true
credits = { data = 0, action = 0 }

[[assertions]]
id = "C1"
claim = "Every case in cases.csv gives the expected answer"
kind = "deterministic"
bar = "0 misses"
result = "passed"
evidence = "line check (offline) and pina-clay test functions (in Clay): 13 of 13 right"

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
