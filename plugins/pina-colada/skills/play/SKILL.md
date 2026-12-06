---
name: play
description: Build the person's Champion play from the five installed functions, or one of their own plays on the same made up company (Tallywise). It reads the company profile first and opens with the use case; a short grill (six questions at most, each with a pick, only real choices) turns their words into the spec sheet and the Spec Approval, then the play is built, tested on sample rows and put into Clay. Use for "/pina-colada:play", "build a play", "build the champion play", or "I want a play that ...".
---

# The Pina Colada play

The person tells you the play they want. You grill them, write the spec sheet, get the yes, then build.
Work from the kit folder. If `line` is not found, use `bin/line`; the same for `pina-clay`.

## 0. Look first, ask second

Facts are yours to find, never the person's to answer. Before the first question, read:

- `COMPANY.md`: who the person is in this kit (Tallywise, a made up company), and the company profile.
  Every fact in it is known: what Tallywise sells, its size, who it sells to, the buyer and champion titles,
  the sales team, the tools, the goals. Never ask a question it answers: not who the company is, what it
  sells, its size, its buyers, its countries or its owners.
- `functions/*/function.toml`: the five building blocks, their inputs and outputs.
- `plays/README.md`: the brief. `decisions/mover.toml` and `decisions/champion.toml`: the rule values.
- `golden/expected.csv`: what each of the 20 sample rows must give, and which step decides it (`decided_by`).
- `line status`: the five functions are there. `pina-clay status`: which are in Clay already.

The build id is `champion` for the Champion play. If the person asks for another play, see section 4.
If the play's folder exists, run `line status` and resume at its station.

## The first words: the use case, then Q1

Your first message starts with the use case in two or three sentences, before the first question.
For the Champion play, say it like this (their start line may change the words, never the facts):

"You are Tallywise: you already have your customers and their champions, and you watch those champions
for one signal, a job change. This play takes one job change and says moved (tell the owner), review (a
person checks it) or out (not a lead). Six quick questions, each with my pick, then the spec sheet."

Then ask Q1 in the same message. For another play (section 4), say its use case the same way.

## 1. The grill: six questions, then the yes

**The guard.** The 20 sample rows prove one play. Each question's pick is that play, so a person who
takes every pick ends with a play that passes 20 of 20. Every answer lands in one of two places:

- **It keeps the 20 rows the same** (their own words for the job, a name, a note for the rep): take it, and
  write it into the spec sheet.
- **It would change a row, or needs a step the five functions do not have** (a CRM write, a Slack DM, an
  ICP check, a new rule value): keep the pick for the build. Name the sample rows it would change (from
  `decided_by` and `why` in `golden/expected.csv`), and write the idea as a `Later:` line in "What it does
  not do". Say in one line: "The sample rows prove the pick. Your change is on the Later list: after the
  workshop it is one more build, with its own rows."

**The shape of each question.** One question a turn. Number it (`Q1 of 6`). One or two short sentences
that use the person's own words from their start line, then your pick on its own line. Word it so `y`
takes the pick. Under every question print: `y = take the pick · all = take every pick left · or say it
your way`. On `all`, take the picks for every question left and go to the spec sheet. A person who says
nothing in the start line gets the picks too.

| # | The decision | Your pick (the tested play) |
|---|---|---|
| Q1 | The job | For one job change of a past buyer, say moved, review or out. Their sentence becomes "What it does" |
| Q2 | The building blocks | All five: Clean LinkedIn URL (the person), Clean Domain and Clean Company Name (old and new company), Move check, Title check |
| Q3 | Who decides first | The person link first, then the move, then the title. Only a real move reaches Title check |
| Q4 | The rule values | Read from `decisions/` as they are: 12 months, confidence 90, the side role words, the buyer and the out title words. Name the values in the question |
| Q5 | A row the play cannot be sure of | Review, so a person checks it: low confidence, no start date, no new company, a Sales Navigator link |
| Q6 | What the play writes | One status, one reason and the step that decided. Nothing else: no CRM, no message, no email search |

If the start line already answers a question, skip it and say which pick their words took. Six questions
is the cap: ask no seventh.

## 2. The spec sheet and the yes (station: spec)

1. Run `line new play champion`. Fill `plays/champion/BUILD.md`: the human part in their words, under 200
   words. "How it flows" has 7 steps: the row, Settings, the person, the two companies, the move, the
   title, the status. In the contract add a `[[questions]]` row for each of Q1 to Q6: `id`, `question`, `default`
   (the pick) and `answer`. The `answer` holds the full rule the person took, never a bare `y` (Gate A
   check A17). A pick taken by `all` also gets `assumed = true` and `priority = "P1"`. Three success checks: the 20 golden
   rows (golden), odd inputs give a status (deterministic), the blind reviewer on `holdout/` (holdout).
   The spec page shows the rule values: one `[[rules]]` row each, in plain words, with `value` (the pill:
   "12 months", "90", "Side roles", "Buyer titles", "Out titles"), `means` (one sentence: what it decides)
   and `tone` ("out" for a value that sends a row out, "ok" for one that lets it through, else "").
2. Write `plays/champion/play.toml` with the trigger and the step list (Gate A checks A6 and A19 read it):
   the play `name`, a `name` for each step (Clay shows it on the canvas), and on the last step, the status
   code step, its `outputs` (`status`, `reason`, `decided_by`, `detail`, `person_key`). The step order
   follows Q3. Each step's inputs and the code wait for the yes. Nothing in `play.toml` changes after the
   Publish Approval: a change there means a new Gate B and a new yes.
3. Run `line gate A champion` and fix every FAIL line. Then run `line spec champion --open`: it makes the
   spec page, the one page the person reads before the yes, and opens it in the browser once a build.
   Never open it another way. After a change to the spec sheet, run it again and ask the person to refresh
   the tab. In the chat, show the human part as it is in the file.
4. Ask: "Is this the play you want? Say yes in your own words." On the yes:
   `line approve champion A --by "<their name>" --words "<their words>"`, then `line move champion build`.

## 3. After the yes: build, verify, publish

The stations follow the kit's `CLAUDE.md`. For this play:

1. **Build.** Write `settings.toml` (every rule value from a key in `decisions/`; fixed: `as_of` is the run date
   of the golden rows, named in row JC-06 of `golden/expected.csv`,
   `linkedin_host = "linkedin.example"`, `dry_run = "true"`), the rest of `play.toml` (each call step's inputs) and `status.py`
   (`handler(context)`, imports json, re and time only). Run
   `line run play champion --rows data/job_changes.csv --expected golden/expected.csv` until 20 of 20.
2. **Verify.** `line move champion verify`, then `line mechanical champion` until `RESULT: pass`. Before
   you start the reviewer, tell the person the wait: "The blind review takes about 10 minutes. I will tell
   you when it is done." Start the `reviewer` agent with the build id and the path of `BUILD.md` only.
   One round is the plan. Fix a finding that makes a row wrong. A finding that would change a rule the
   person said yes to goes to the "Later" list, not into this build: a rule change needs a new spec yes.
   A second round runs only after a fix to the code. Answer each finding in `build-1.md`.
   Set each check you ran to `result = "passed"` with its evidence.
3. **Proof page.** Run `line proof champion --open`. It opens the page in the browser once a build; never
   open it another way. Show the person the counts and the items under "Take a look at these", in the
   page's own plain words. The coded detail is in `proof-detail.md`, for you, not for the person.
4. **Publish.** `line move champion publish`, `line gate B champion`, show it. Ask: "Is the Champion
   play ready to go into Clay? Say yes in your own words, and name the play." Their words must name it
   ("yes, publish the Champion play"): `line approve champion B` refuses a yes that does not, such as
   "ok, go on". Then run `pina-clay whoami` and ask: "Is workspace <id> (<name>) your own, not a
   client's? Name it in your answer." Record their words: `pina-clay mine --workspace <id> --words
   "<their words>"`. It refuses words that do not name the workspace, and every write waits for it.
   A yes to another question is not this answer. Say the cost: 0 credits. Then
   `pina-clay install --only champion --workspace <ws>` and `pina-clay test play --play champion --workspace <ws>`.
   Show the 20 rows: moved, review and out. End with the play's Clay link, as `pina-clay test play` and
   `pina-clay status` print it. Count each status from the
   files, never from memory: `golden/expected.csv` holds 10 moved, 4 review and 6 out. Before you say a
   build is "in Clay", read `pina-clay status`: it must name the workspace and the build. Run `line proof champion --open` again:
   the page adds the Clay column; ask the person to refresh its tab.

## 4. Another play: the person's own use case

The person may ask for another play on the same company and data: one of the four in
`workshop/EXTRA-PATH.md` (a champion promoted, a new finance leader at a customer, a customer hiring,
the right owner and a fit company) or their own idea. Read `COMPANY.md`, `data/README.md` and that file
first.

1. **The id.** A short id from their words, such as `promoted` or `new_leader`. Never `champion`.
   A play sees one row at a time. When the ask works across rows (find duplicates, keep one of each), say
   so in the first words, before Q1: the play gives each row a key, and one small step after the run marks
   the duplicates: `line duplicates <the run output csv> --key <column>`. It marks each row keeper,
   duplicate or no key, on the laptop, for 0 credits. Offer it as the last step of the plan.
2. **The first words.** The use case in two or three sentences: who they are (Tallywise), the data it
   reads (the file in `data/playground/`), what it says for each row.
3. **The grill.** Six questions at most, the same shape (one a turn, numbered, each with a pick, `y` and
   `all`). Ask only real choices: the statuses and what each means, which blocks, the order, the rule
   values that are not in `decisions/` yet, what goes to review, what it writes. A value already in
   `decisions/` is read, not asked. A new rule value becomes a new ruling in `decisions/`, with the
   person's own words as its source.
4. **The sample rows.** About 10 rows from the playground file, picked to cover each status and each
   odd input. Write them to `plays/<id>/rows.csv` and their answers to `plays/<id>/expected.csv` (the
   columns of `golden/expected.csv`). Show the person the answers in a short table: they are part of the
   spec, and the Spec Approval covers them.
5. **The stations.** The same as the Champion play: `line new play <id>`, the spec sheet, Gate A, the yes,
   then build and run `line run play <id> --rows plays/<id>/rows.csv --expected plays/<id>/expected.csv`
   until every row is right, verify, Gate B, the yes, publish. `line check`, `line mechanical`, `line proof`
   and `pina-clay test play` read `plays/<id>/rows.csv` and `expected.csv` by themselves. Never change the
   kit's tools (`bin/`, `plugins/`) for a play. A step the five functions do not have is a new function:
   build it first with the `build-function` skill, spec first.
