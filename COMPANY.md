# You are Tallywise

Tallywise is a made up company. In this kit, you play it.

**Who you are.** You work in sales operations at Tallywise, a software company in Bilbao, Spain, with
180 people. Tallywise reads supplier invoices, sends them for approval and pays suppliers on time.
Finance teams at mid size companies in Western Europe buy it.

**Who buys.** A finance leader signs: a CFO, a finance director, a controller, a finance manager.
A **champion** is a person at a customer who bought Tallywise or pushed for it.

**What you already have.** Your customers and their champions, from the CRM. You already have the
people. You do not search the whole market for strangers.

**What you are looking for.** One signal: a champion changes jobs. A champion who moves to a new
company knows Tallywise and often buys again there. Today your reps hear about it months later, by
chance. You want the account owner to hear within a week.

**What we build together.** The Champion play. For one job change of a champion, it says **moved**
(tell the owner), **review** (a person checks it first) or **out** (not a lead). It runs on made up
rows, in your own Clay workspace, for 0 credits.

**Where the rules came from.** Three calls with the Tallywise team (`sources/calls/`). Each rule the
play uses is in `decisions/`, with the quote it came from. The calls are the inputs; the spec is
what we make of them.

**After that, your own use case.** The same company and data hold four more plays: a champion who
was promoted, a new finance leader at a customer, a customer that is hiring, and the right owner
for each mover. See `workshop/EXTRA-PATH.md`. Or bring your own.

Start: `/pina-colada:play`. The data is in `data/` (the guided 20 rows) and `data/playground/`
(more to play with). Everything is made up: no real person or company.

---

## The company profile (facts for Claude Code)

Claude Code reads this part as known fact. It never asks the person a question this part answers.

### The company

| Fact | Value |
|---|---|
| Name | Tallywise (made up) |
| Kind of company | B2B software, sold as a yearly subscription |
| Industry | Finance software: accounts payable automation |
| What it does | Reads supplier invoices, routes them for approval, pays suppliers on time, syncs with the ERP |
| Summary | Tallywise helps finance teams at mid size companies close the month faster, with fewer late payments and no lost invoices |
| Founded | 2017 |
| Home city | Bilbao, Spain. Offices in Lyon, Rotterdam and Manchester |
| Employees | 180 |
| Revenue band | 20 to 30 million euros a year |
| Customers | 40 customer accounts in this kit (`data/playground/accounts.csv`) |

### The product and its price

| Plan | What it holds | Price shape |
|---|---|---|
| Core | Invoice capture and approval | Per year, by invoice volume |
| Plus | Core, plus supplier payments and the ERP sync | Per year, by invoice volume |

A typical deal is 30,000 to 90,000 euros a year. A sale takes 3 to 5 months. A finance leader signs.

### Who it sells to

| Fact | Value |
|---|---|
| Company size | 200 to 5,000 employees. Over 5,000 goes to the enterprise team (`decisions/icp.toml`) |
| Countries | Spain, Portugal, France, Belgium, the Netherlands, Germany, Italy, Ireland, the UK |
| Industries | Logistics, manufacturing, retail, hospitality, insurance, energy, software, consumer goods |
| Never | Government and universities (`decisions/icp.toml`) |
| Segments | Mid-market: 200 to 999 employees. Upper mid-market: 1,000 to 5,000 |

### Buyers and champions

| Role | Titles |
|---|---|
| Buyer (signs) | CFO, chief financial officer, finance director, VP finance, head of finance, financial controller, controller, finance manager, accounts payable manager. In Spanish: director or directora financiera, responsable de finanzas, jefe or jefa de contabilidad. The full list: `decisions/champion.toml` |
| Champion (bought it or pushed for it) | Any buyer title, plus a head of procurement, an operations director or a shared services lead who pushed for it. In the CRM: a contact with the role `buyer` or `champion` |
| Never a buyer | An intern, an assistant, a student, a trainee |

### The sales team

| Person | Role | Owns |
|---|---|---|
| Elena Sanz | Head of Sales | Makes the calls on rules and scope |
| Tomás Gil | RevOps lead | The CRM, the champion list, the data |
| Lucía Navarro | Account executive | Spain and Portugal |
| Hugo Lambert | Account executive | France, Belgium and Italy |
| Jonas Keller | Account executive | Germany and the Netherlands |
| Priya Malhotra | Account executive | The UK, and the Irish accounts. Who gets an Irish mover is still open (`decisions/routing.toml`) |

### The tools

| Tool | What Tallywise uses it for |
|---|---|
| CRM | Accounts, contacts and the champion role. The kit uses its export: `data/champions.csv` |
| Clay | The job change signal and the plays. In the kit: your own workspace, 0 credits |
| Slack | Reps get a direct message about a mover (`decisions/handoff.toml`). The workshop play sends none |

### Competitors (made up)

Ledgerlane (a larger rival, strong in the UK), Bilvarro (cheap, small companies only) and Remitto
(payments only, no approvals). A champion who moved may find one of them at the new company.

### Goals this quarter

1. 12 new customers this quarter.
2. A third of new pipeline from past champions.
3. The owner hears about a champion's move within a week, not months later.

### The use case, in one line

Watch the champions Tallywise already has for one signal, a job change, and tell the owner when one
moved to a company that can buy. Not a search of the whole market.
