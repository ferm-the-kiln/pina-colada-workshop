# data/

The data of Tallywise, a made up company (`COMPANY.md`). No row is a real person or a real company.
Every domain ends in `.example`, a name that never resolves, and every LinkedIn URL points at
`linkedin.example` on purpose.

Two sets: the guided 20 rows the workshop builds on, and a larger playground for after.

## The guided set (the workshop)

| File | Rows | What it is |
|---|---|---|
| `champions.csv` | 20 | Tallywise champions: customer contacts with the buyer role, as a CRM export gives them |
| `job_changes.csv` | 20 | One job change per champion, in the shape of a job change signal's output. The play reads it |

`golden/expected.csv` says what each of the 20 rows must give. The play must get 20 of 20.

## The playground (`playground/`)

The same company, with more of everything. The guided 20 champions are in it too.

| File | Rows | What it is |
|---|---|---|
| `accounts.csv` | 40 | Tallywise customers: segment, size, country, industry, owner, plan |
| `champions.csv` | 100 | The 20 guided champions and 80 more, each with its account |
| `job_changes.csv` | 60 | Job changes of 60 other champions: 26 moved, 14 review, 20 out. 4 of them are feed noise |
| `expected.csv` | 60 | What the Champion play gives on each job change, and why |
| `companies.csv` | 26 | The new companies the champions move to, as a company enrichment gives them |
| `new_hires.csv` | 15 | People who just started at a customer: a new finance leader in the buying team, or not |
| `job_posts.csv` | 20 | Open jobs at customers, finance roles and others |

Run your Champion play on the playground: `line run play champion --rows data/playground/job_changes.csv
--expected data/playground/expected.csv`. The tested Champion play gets 60 of 60. Yours may differ on a
noise row: read its `why`, then decide if your play or the row is right.

## The data dictionary

**accounts.csv** (one row per customer)

| Column | Meaning |
|---|---|
| `account_id` | The CRM id of the account, `A-001` to `A-040` |
| `company_name`, `domain` | The customer and its web domain |
| `segment` | `Mid-market` (200 to 999 employees) or `Upper mid-market` (1,000 to 5,000) |
| `employees` | Head count |
| `country` | ISO code: ES, PT, FR, BE, NL, DE, IT, IE, GB |
| `industry` | The industry, as an enrichment names it |
| `owner` | The account executive who owns the account (`COMPANY.md`, the sales team) |
| `plan` | `Core` or `Plus` |
| `customer_since` | The date the first contract started |

**champions.csv** (one row per champion; the guided file has the same columns minus `account_id` and `role`)

| Column | Meaning |
|---|---|
| `crm_contact_id` | The CRM id of the contact, `C-001` to `C-100`. C-001 to C-020 are the guided 20 |
| `full_name`, `first_name`, `email` | The person, as the CRM holds them |
| `linkedin_url` | The person's profile link. The job change signal watches this link |
| `account_id`, `company_name`, `company_domain` | The customer where they bought Tallywise |
| `title` | Their title at the customer |
| `role` | `buyer` (signed) or `champion` (pushed for it) |
| `customer_since`, `account_owner` | From the account |

**job_changes.csv** and **new_hires.csv** (one row per event, the shape of a job change signal)

| Column | Meaning |
|---|---|
| `event_id` | `JC-01` (guided), `PG-001` (playground job change), `NH-001` (new hire) |
| `crm_contact_id` | Joins to `champions.csv`. Blank in `new_hires.csv`: those people are not in the CRM yet |
| `Full Name`, `First Name`, `Person LinkedIn URL` | The person. The link can be a Sales Navigator link or a company page: noise |
| `Previous Company Name`, `Previous Company Domain`, `Previous Title` | The old job |
| `Previous Job End Date` | Blank when the old job has not ended (a side role, a promotion, or a slow feed) |
| `New Company Name`, `New Company Domain`, `New Company LinkedIn URL` | The new job. The domain can be blank, have `www.`, or be a full web address |
| `New Title` | The new title, any case, sometimes with stray spaces |
| `Start Date` | `2026-09-01`, `2026-09` or `Sep 2026`. Blank happens |
| `Confidence` | 0 to 100, how sure the signal is. Blank or text (`95%`) happens |

In `new_hires.csv` the new company is always a Tallywise customer (`accounts.csv`).

**expected.csv** (the answers, same shape as `golden/expected.csv`)

| Column | Meaning |
|---|---|
| `expected_status`, `expected_reason` | What the play must say: moved, review or out, and the reason code |
| `decided_by` | The step that decided: a function, or `status` for the play's own rule |
| `case`, `why` | What the row tests, in words, and the ruling behind it |

**companies.csv** (one row per new company, the shape of a company enrichment)

| Column | Meaning |
|---|---|
| `Domain`, `Name`, `LinkedIn URL` | The company |
| `Employee Count` | Head count as text: `1,250` with a comma, or blank |
| `Country` | Mostly an ISO code; a feed also gives `España`, `Portugal` or `U.K.` |
| `Industry` | Two are outside the ICP on purpose: government and a university |

**job_posts.csv** (one row per open job at a customer)

| Column | Meaning |
|---|---|
| `post_id`, `account_id`, `company_name`, `company_domain` | The post and the customer |
| `job_title` | The open role, in the local language at times |
| `country`, `posted_on`, `url` | Where, when, and a link on `jobs.example` |

## How close is the shape to Clay?

Close, not exact. Before you map a real Clay table to a play, open one real event and compare column by
column.

## Why made up

A real job change signal needs real LinkedIn URLs and spends credits on every record it checks. These
rows let the whole room build and test for 0 credits.
