# Pina Colada workshop kit

![The spec page the kit makes for the Champion play: the flow in seven steps, the rule values, the success checks and the yes](examples/spec-page.png)

The spec page the kit makes before your first yes. The proof page comes before your second yes. Both are
in [`examples/`](examples/), finished, with made up Tallywise data.

## Who you are, and what we build

**You are Tallywise**, a made up software company in Bilbao. Tallywise sells accounts payable software
to finance teams at mid size companies in Western Europe. A **champion** is a person at a customer who
bought it or pushed for it.

**You already have the people:** your customers and their champions, from the CRM. You do not search the
whole market. You watch your own champions for one signal: **a job change**. A champion who moves often
buys again at the new company, and the account owner should know within a week.

**Together we build the Champion play.** For one job change of a champion it says **moved** (tell the
owner), **review** (a person checks it) or **out** (not a lead). It runs on made up rows, in your own
Clay workspace, for 0 credits. After that, try one of four more plays on the same data, or your own
(`workshop/EXTRA-PATH.md`).

The whole story on one screen: [COMPANY.md](COMPANY.md). The rules came from three made up calls
(`sources/calls/`) and live in `decisions/`, each with its quote.

## How it works

Build a Clay play from functions the way a factory does: a short spec, a yes, a build, tests, a second yes,
then live. The five functions in the kit are the building blocks; the Champion play is what you build.
This kit is the factory, lite. It runs in one Claude Code session on your own laptop.

## Set it up: one line

Open Claude Code in any folder and paste this line:

```
https://github.com/ferm-the-kiln/pina-colada-workshop set this up
```

Claude Code reads [SETUP.md](SETUP.md) and does the rest: it checks git and Python, copies the kit to
`~/pina-colada-workshop`, adds the kit plugin and the Clay plugin there, and runs the kit's own tests.
Then it asks you to open Claude Code in the kit folder, where it installs the Clay program and signs you in.

If the line does not work: `git clone https://github.com/ferm-the-kiln/pina-colada-workshop ~/pina-colada-workshop`,
then `cd ~/pina-colada-workshop && claude`, and say "do SETUP.md".

## What only you do (about 3 minutes)

1. Say yes to each command Claude Code asks about, and to the folder trust screen.
2. Restart Claude Code in the kit folder: `/exit`, then `cd ~/pina-colada-workshop && claude`, then type
   "finish the set-up".
3. Sign in to Clay in your browser: type `! clay login` when Claude Code asks.
4. Check the workspace name Claude Code shows you. Use your own workspace, never a client's.

You need: a Mac or Linux laptop, Claude Code, git, Python 3.11 or newer (on a Mac, the python.org installer:
the python3 from Apple's tools is often too old), and a Clay workspace on a plan with workflows and functions.
Every step in the kit costs 0 Clay credits.

## What is inside

| Folder | What it holds |
|---|---|
| `functions/` | Five functions, each with its spec sheet (`BUILD.md`), the Clay code step (`step.py`) and its test cases |
| `plays/` | The play you build: Champion. It calls the five functions and decides moved, review or out. The brief is `plays/README.md` |
| `COMPANY.md` | Who Tallywise is, what it has, what it looks for, and the full company profile |
| `data/` | Made up rows for Tallywise: the guided 20 (champions and their job changes) and a playground of 40 accounts, 100 champions and 60 job changes |
| `decisions/` | The rule values the play reads (buyer titles, how old a move may be), each with its quote |
| `sources/` | The made up calls with the Tallywise team: where every rule came from |
| `golden/` | What each sample row must give |
| `holdout/` | Rows for the blind reviewer only. The builder never opens them |
| `workshop/` | The workshop steps, the run of show and the extra path |
| `plugins/pina-colada/` | The factory: `line` (stations and gates), `pina-clay` (puts the functions into Clay) and its skills |

## The two paths

- **Base path** (the workshop): put the five functions into your Clay workspace, tell the play skill
  (`/pina-colada:play`) the play you want, answer its six questions, and it builds the Champion play from
  the five functions, tests it offline, puts it into Clay and runs the 20 sample rows through it. A manual trigger, dry run,
  no Audiences and no CRM. Fast? Build one more function: Clean First Name (`workshop/STEPS.md`).
- **Your own use case** (after): four more plays on the same company and data (a champion promoted, a new
  finance leader at a customer, a customer hiring, the right owner for a mover), or your own idea. 0 credits.
  See `workshop/EXTRA-PATH.md`.
- **Extra path** (at home): wire the play to Audiences and a job change signal. Same file.
  It needs Audiences and signals on your plan, and a signal spends credits.

## The commands

In Claude Code, `/pina-colada:play <the play you want, in your words>` starts the play skill. The factory
here is Pina Colada, lite, at 0.32.0: Gate A refuses a bare "yes" as a spec answer (A17), and Gate B needs
the proof page, one page to read before the Publish Approval (B17).

```
bin/check                                   all tests, offline
line status                                 where each build stands
line new play|function <id>                 a new build: the spec sheet and the files
line gate A <id>                            is the spec sheet complete?
line mechanical <id>                        every check a script can run, before each review round
line spec <id> --open                       the spec page: the one page to read before the Spec Approval
line proof <id> --open                      the proof page: counts, rows and what needs a second look
line gate B <id>                            ready to publish? (needs a passed mechanical check, a review and the proof page)
pina-clay whoami                            the Clay workspace you are signed into
pina-clay mine --workspace <id> --words "..."   your words name it as your own (every write waits for it)
pina-clay install --functions --workspace <id>   put the five functions into that workspace
pina-clay update --only <id> --workspace <id>   after you change a build: take out the old copy, make it again
pina-clay test functions --workspace <id>   run every case in Clay
pina-clay test play --workspace <id>        run the sample rows through the play in Clay
pina-clay clean --workspace <id> --yes      take out everything the kit made (--only <id>: one build)
```

Licence: MIT (see `LICENSE`). Not under MIT: the name, logos and clay pictures in `brand/` are brand
assets of The Kiln, and the fonts are under the SIL Open Font License (see `NOTICE`).
