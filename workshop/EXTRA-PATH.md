# After the workshop: your own use case, or the real feed

Two ways on. Your own use case runs offline on the made up data, for 0 credits. The real feed wires the
Champion play to Audiences and a job change signal, and spends credits.

## Your own use case: four more plays for Tallywise

The same company (`COMPANY.md`), the same five functions, the data in `data/playground/`. Type the line
in Claude Code in the kit folder. The play skill reads the company profile, asks only the choices that
are yours, and has you agree on about 10 sample rows and their answers before it builds: that is your
success check, the way `golden/expected.csv` is for the Champion play. Then the same stations: spec,
yes, build, verify, yes, live. Each play gets its own folder in `plays/`.

**1. A champion was promoted.** A champion who gets a bigger finance title at the same customer can
sign for more: the owner pitches the Plus plan. The rows: the six "promoted, same company" job changes in
`data/playground/job_changes.csv` (Move check says `NO_MOVE`, so the Champion play calls them out), plus
the other job changes as rows that must stay out. Blocks: Clean Domain, Clean Company Name, Move check,
Title check.
`/pina-colada:play I want a play that tells the account owner when a champion is promoted at the same customer`

**2. A new finance leader joined a customer.** A new CFO at a customer did not choose Tallywise and may
replace it. The owner should meet them in their first month. The rows: `data/playground/new_hires.csv`
(15 people; some have a buyer title, some do not, one has low confidence, one has no start date), joined
to `accounts.csv` on the domain. Blocks: Clean Domain, Move check, Title check.
`/pina-colada:play I want a play that tells the owner when a new finance leader starts at one of our customers`

**3. A customer is hiring for its finance team.** A customer that posts accounts payable or finance
jobs is growing its team: more invoices, a bigger plan, or a new person to win over. The rows:
`data/playground/job_posts.csv` (20 posts, finance roles and others, some in Spanish, German, French or
Italian). You decide which job words count; that is a new ruling with your own words as the source.
Blocks: Clean Domain, Title check with your words.
`/pina-colada:play I want a play that flags a customer that is hiring for its finance team`

**4. The right owner, and a fit company.** The Champion play says moved, but not who gets the mover or
whether the new company can buy. This play reads `data/playground/companies.csv` and the rulings in
`decisions/icp.toml` and `decisions/routing.toml`. Two catches wait in the sources: the weekly call
settled Italy, but `routing.toml` still holds a draft (land it first, `decisions/README.md`), and
Ireland has no owner yet, so an Irish mover goes to review. Blocks: Clean Domain and a new function for
the size and country (spec it first).
`/pina-colada:play I want a play that checks each mover's new company against our ICP and picks the owner`

Or bring your own: `/pina-colada:play I want a play that ...` in your words.

## The real feed: wire the play to Audiences and a job change signal

At home, after the workshop. This path spends credits and needs more of your plan:
Audiences and signals (Clay's pricing page lists them on Launch and up). Read the price in your workspace first.

The base path runs the play from a manual trigger on made up rows. The extra path feeds it real events.

1. **The champion list.** Import your past buyers into Audiences (people), with their LinkedIn URLs.
   Make one segment: the champions to watch. Start small: 10 people.
2. **The signal.** Make a job change signal on that segment. Read its look back setting and its price
   per person checked. A signal bills every person it checks on every run, not only the movers.
3. **The trigger.** In the play workflow, add an audience signal trigger on that signal. Map its fields to
   the play's trigger fields (`Full Name`, `Person LinkedIn URL`, the old and new company, `New Title`,
   `Start Date`, `Confidence`). Compare one real event with `data/job_changes.csv` column by column.
4. **The as_of date.** Set `as_of` in `plays/champion/settings.toml` to blank: the play then uses today.
   Then run `pina-clay update --only champion --workspace <id>`: Clay gets the new settings only that way.
5. **Dry run first.** Keep `dry_run = "true"`. Read a week of statuses before any write.
6. **The write.** Add your own step that writes the status to the person record, behind the dry run
   switch. That is a new function: build it with the factory, spec first.

Each change is a build: spec sheet, Gate A, build, test, Gate B. The factory does not skip a yes.
