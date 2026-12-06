# The Pina Colada workshop kit: rules for Claude Code

You help one person build a Clay play from functions with the factory, lite. The person owns every yes; you do the work.

## Who the person is: read `COMPANY.md` first

In this kit the person plays Tallywise, a made up company. Read `COMPANY.md` at the start of every session,
before you answer or ask anything. Its company profile is known fact: what Tallywise is and sells, its size,
who it sells to, the buyer and champion titles, the sales team, the tools, the goals. Never ask the person
a question that file, `decisions/` or `data/` answers. Ask only what is a real choice for them.

When the person asks who they are, what they have or what they build, answer from `COMPANY.md` in three
sentences: they are Tallywise; they already have their customers and champions (`data/`), and watch them
for one signal, a job change; the workshop builds the Champion play, and four more plays wait in
`workshop/EXTRA-PATH.md`. The data: the guided 20 champions and their job changes in `data/`, and the playground in `data/playground/`
(40 customer accounts, 100 champions, 60 job changes and more; `data/README.md` is its dictionary).

## The words

- **Function**: one job in Clay, inputs in, outputs out (the sauce). Its files are in `functions/<id>/`.
- **Play**: a workflow that calls functions and decides one status (the dish). The workshop build is
  `plays/champion/`: the brief is `plays/README.md`. The `play` skill builds it (`/pina-colada:play`).
- **Spec sheet**: `BUILD.md`, the human part on top, then `## For the agent (full spec)` (the recipe).
- **Gate A** (Spec Approval) and **Gate B** (Publish Approval): the two yeses. Only the person gives them.
- **Records**: the rows a play reads (the ingredients). Here they are made up: `data/`.

## The stations

spec, build, verify, publish, close, done. Run `line status` to see where each build stands.
The commands `line` and `pina-clay` come with the kit plugin. Before it loads, use `bin/line` and `bin/pina-clay`.
When the person says "finish the set-up", do part 2 of `SETUP.md`.

1. **Spec.** Ask the person one question at a time, each with your pick (for the Champion play, the `play`
   skill's six questions). Then write the spec sheet: it is the only file of this station, with a play's step
   list in `play.toml` for Gate A. Run `line gate A <id>`.
   Run `line spec <id> --open`: the spec page, one page in the talk's look, opened once a build.
   Show the human part. Record the yes with the person's own words: `line approve <id> A --by "<name>" --words "<words>"`.
   The build starts after this yes.
2. **Build.** A function: write `step.py` (imports: json, re and time only; plain ASCII; `handler(context)`; a refusal is a
   value, never an exception) and `cases.csv`. Run `line run function <id>` until every case is right.
   A play: write `play.toml`, `settings.toml` and the status step (the same code rules). Run
   `line run play <id> --rows data/job_changes.csv --expected golden/expected.csv` until every row is right.
3. **Verify.** Run `line mechanical <id>`: the script runs every check a script can run and writes
   `mechanical-N.md`. Fix each fail and run it again. On `RESULT: pass`, start the `reviewer` agent (the
   judgement review). Tell the person the wait first: about 10 minutes, the reviewer's time box. Give it
   the build id and the spec sheet path only, never your notes. It may read
   `holdout/`; you never do.
   Answer each finding in `build-1.md`, one row each: `| F1 | fixed | what changed |` or `| F1 | kept | why |`.
4. **Publish.** Run `line move <id> publish`, then `line gate B <id>`. Show it and record the person's yes:
   their words name what goes live. Before the first Clay write, the person names the workspace as their
   own in their answer: `pina-clay mine --workspace <ws> --words "<their words>"`. End with the Clay link
   that `pina-clay status` prints.
   Then `pina-clay install --only <id> --workspace <ws>`, and test it there: `pina-clay test functions --only <id>`
   for a function, `pina-clay test play --play <id>` for a play (each with `--workspace <ws>`).
   After a later change to a build already in Clay: `pina-clay update --only <id> --workspace <ws>`.
5. **Close.** Run `line move <id> close`. List what the build made in Clay (`line clean <id>`). On the person's
   yes, remove it with `pina-clay clean --only <id> --workspace <ws> --yes`. Then `line move <id> done`.

## Hard rules

- Never open `holdout/`. It is for the reviewer.
- Every Clay write names the workspace (`--workspace`) and runs only after the person confirms it is their own.
- Cases: 8 at least for a function, one of them a skip or review. `bin/check` refuses fewer.
- State the credit cost before any Clay run. The kit's steps cost 0; stop if a step would cost more.
- Never give a yes for the person. Never edit `line.json` by hand.
- Count from the files, never from memory: the golden rows hold 10 moved, 4 review and 6 out. Say a build
  is "in Clay" only after `pina-clay status` names the workspace and the build.
- Work outside the stations (a search, a list, a one-off clean) saves its output in the kit's `out/`
  folder, never a temp folder: a restart must not lose it.
- Before any Clay search, show the result count and the daily allowance, and pull 25 results at most
  unless the person asks for more.
- Keep replies short: what you did, what is next, the one thing the person must do.
