# The workshop steps

Read `COMPANY.md` first (one screen): you are Tallywise, you already have your customers and their
champions, and you watch those champions for one signal, a job change.

You build the Champion play from five functions with the factory, lite, and put it into your own Clay
workspace. The functions are the building blocks; the play is the dish. Every step costs 0 Clay credits.
Paste each prompt into Claude Code in the kit folder.

The play you build: **Champion**. For one job change of a past buyer, it decides moved, review or out.
It calls Clean LinkedIn URL, Clean Domain, Clean Company Name, Move check and Title check, then sets one
status. The brief is `plays/README.md`.

## Before the day

`CHECK: PASS` and Clay signed in (`SETUP.md`). `line status` shows the five functions "Ready".

## Step 1. The building blocks in your Clay (5 minutes)

> Install the five functions in my Clay workspace.

Claude Code shows your workspace and asks if it is your own. Say yes only if it is. The install takes
about 70 seconds. Open Clay meanwhile: you see a "Pina build: ..." workflow for each function.

Checkpoint: five functions made, 0 credits.

## Step 2. Say the play you want (10 minutes)

Start the kit's play skill and say, in your own words, the play you want:

> /pina-colada:play I am trying to build a champion tracking play that ...

The skill asks you six questions, one at a time, each with its pick. Type `y` to take the pick, `all` to take
every pick left, or say it your way. An answer the 20 sample rows cannot prove goes on a "Later" list in your
spec sheet, with the rows it would change; the build keeps the pick. It writes `plays/champion/BUILD.md` and
runs Gate A.

Checkpoint: `line gate A champion` shows no FAIL line. Read the human part. If it says what you want, say
yes in your own words. That is your Spec Approval.

## Step 3. Build and verify (8 minutes)

> Next station.

Claude Code writes `play.toml` (one call per function), the settings and the status step, and runs the 20
sample rows until all are right. Then `line mechanical` runs every check a script can run, and the reviewer
agent checks the play blind.

Then `line proof champion` writes the proof page: the counts, the rows and what needs a second look.

Checkpoint: `mechanical-N.md` says `RESULT: pass`, each review finding has an answer, and you read the
proof page.

## Step 4. Publish and run in Clay (8 minutes)

> Next station.

Claude Code runs Gate B and shows it. Read "Take a look at these" on the proof page first. Your yes is the
Publish Approval. Then it puts the play into your
workspace and runs the 20 sample rows there.

Checkpoint: "20 of 20 rows right" in Clay. Open the play: one call step per function, and the runs say
moved, review or out.

## Step 5. Close (3 minutes)

> Close the build. List what it made in Clay.

Keep it, or clean now: `pina-clay clean --workspace <ws>` lists what the kit made; `--yes` removes it, and
nothing else.

## Fast? Build one more function

> Build a new function: clean_first_name. It makes a first name fit for an email greeting.

"IRENE" gives "Irene", "jean-luc" gives "Jean-Luc", a blank gives skip. The same stations: spec, yes, build,
verify, yes, live.

## After: your own use case

Four more plays on the same company and data, each with the line that starts it: `workshop/EXTRA-PATH.md`.

## Stuck?

- `line status` says where each build stands and what is next.
- `bin/check` tells you what fails, offline.
- Ask your neighbour, or raise a hand.
