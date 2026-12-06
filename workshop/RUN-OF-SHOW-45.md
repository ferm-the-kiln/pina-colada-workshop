# Run of show: the 45 minute build

For the host, when the hands-on part has 40 to 50 minutes. The 60 minute plan is `RUN-OF-SHOW.md`.
The room puts the five functions into Clay, then builds the Champion play from them with the factory:
spec sheet, yes, build and verify, yes, live, and the 20 sample rows run in Clay. The lesson: the
functions are the building blocks, the play is the dish. The yes at Spec Approval (Gate A) stays in
every version of this plan.

## Times measured in a real Clay workspace

Full runs, each in a fresh copy of the kit, with Claude Code (Opus 5.5) driven by the room's
own prompts. 0 credits spent. "Claude Code" is the agent's own time; add the person's reading and typing.
Run 3 is the room's path: the play skill (`/pina-colada:play`) with six questions.

| Step | Run 1 (no questions) | Run 2 (4 questions) | Run 3 (play skill, `y` to each) |
|---|---|---|---|
| Install the five functions (`pina-clay install --functions`) | about 70 s | 84 s | 655 s: a Clay certificate error stalled the first try; the same command again finished it |
| The grill | none | in the spec turn | 29 s for six questions |
| Spec sheet and Gate A | 1 min 53 s | 2 min 4 s over 5 turns | 61 s |
| Yes A, build, 20 rows offline, mechanical check, blind review, fixes, Gate B shown | 1 min 58 s | 3 min 31 s | 3 min 39 s |
| Yes B, play into Clay, 20 rows run in Clay | 2 min 15 s | 2 min 34 s | 4 min 37 s (one network timeout, then a clean retry) |
| **The play path, Claude Code only** | **6 min 6 s** | **8 min 9 s** | **9 min 46 s** |

**The grill, fast and slow.** The same skill, two people:

| | Fast: `y` to each pick | Slow: own words, four answers off the tested path |
|---|---|---|
| Questions asked | 6 | 5 (the start line answered Q1) |
| Claude Code time, questions | 29 s | 48 s |
| Claude Code time, spec sheet and Gate A | 61 s | 61 s |
| Reading and typing (estimate) | about 1.5 min | about 6 min |
| **The grill to the yes, in all** | **about 3 min** | **about 8 min** |
| What the build gave | 20 of 20 offline and in Clay | 20 of 20 offline; the four answers on the Later list |

With reading and typing, plan 15 to 20 minutes for the play path. It fits 45 minutes. Not timed: a slower
model (an attendee on a smaller plan may run Sonnet), and a room of 30 laptops on one wifi. Run 3 shows the
wifi risk: two Clay network errors cost about 10 minutes. The fix each time was the same command again.

## Minute by minute

"The room" means every attendee on their own laptop. "Host only" means the host shows it on the big
screen and the room watches.

| Min | Step | Who | The room does | The host shows and says |
|---|---|---|---|---|
| 0 to 3 | Open | Host only | Hands up: who has `CHECK: PASS` and Clay signed in? Pair up anyone without | What we build: the Champion play, from five functions. The four moves: spec, yes, build and test, yes |
| 3 to 7 | 1. The building blocks | Room | "Install the five functions in my Clay workspace." Say yes only to your own workspace. Open Clay: five "Pina build: ..." workflows | One function open in Clay: its Rules step, the code word for word. Read a credit estimate out loud: 0. "These are the building blocks" |
| 7 to 17 | 2. Say the play you want | Room | `/pina-colada:play` and one sentence: the play they want. Six questions: `y` takes the pick, or say it your way. Read the human part. Say yes in your own words | Your own start line on screen. Answer one question off-path out loud ("make it 6 months") and show the Later line with the 5 rows it would change. Gate A on screen |
| 17 to 25 | 3. Build and verify | Room | "Next station." Watch `play.toml` (one call step per function), then the 20 rows offline, then the reviewer | `play.toml`: the play is only calls to functions plus one status. Then one review finding and its answer |
| 25 to 33 | 4. Publish | Room | "Next station." Read Gate B, say yes. The play goes into Clay and the 20 rows run there | The play canvas in Clay: Settings, five calls, Status. The Runs tab: 20 done, 0 credits |
| 33 to 38 | 5. The results | Room | Open one run of each kind in Clay: moved, review, out. Which step decided it? | One "out" row: Title check said NOT_BUYER, so the play stopped there |
| 38 to 41 | 6. Close | Room | "Close the build. List what it made in Clay." Clean now, or keep it and clean at home | "The clean deletes what the kit made, and nothing else" |
| 41 to 45 | Wrap | Host only | Questions | The four moves on one line. Where the kit lives. Next: a new function (Clean First Name), or the extra path (`EXTRA-PATH.md`) |

Fast people who finish step 4 early build Clean First Name (`STEPS.md`, "Fast? Build one more function").

## To reach 40 minutes

Cut in this order, and stop as soon as you are on time:

1. Step 5 becomes host only: you open the three runs, the room watches. Saves 3 minutes.
2. In step 2, the room answers one question for real, then types `all` (take every pick left). Saves 3
   minutes. The yes itself stays.
3. Close becomes host only: show the dry list once; the room cleans at home. Saves 2 minutes.

Never cut the yes at Spec Approval, and never skip reading Gate B before the second yes.

## With 5 spare minutes (the 50 minute slot)

Change one decision and watch the play follow it. Edit `decisions/mover.toml`: a move may be 6 months old,
not 12. Then `bin/check` (the golden rows now fail: that is the point), and in Clay
`pina-clay update --only champion` and `pina-clay test play`. The point to land: the rule values live in
`decisions/`, not in the play, so a business change is one line.

## Recommendations for the host

**Pre-work (send a week before, check the day before).**
- Every attendee finishes `SETUP.md` at home: `CHECK: PASS`, Clay signed in, `pina-clay whoami` shows their own workspace.
- Every attendee checks their Clay plan has workflows and functions (Launch and up), or starts a trial.
- Ask for one reply: "done" or "stuck at step N". Count the stuck ones; that is your helper load.

**Helpers.**
- One helper for every 8 to 10 people, at the back, on a fixed row each.
- Each helper has built the play once from a fresh copy and knows the Fallbacks table in `RUN-OF-SHOW.md`.
- Helpers fix set-up problems in the first 7 minutes only. After that, a stuck person pairs up.

**Pairing.**
- Pair by default anyone with no Clay plan, no Claude Code login or a failed set-up, with a neighbour who has all three.
- The pair shares one laptop; the person without a plan answers the spec questions and gives the yes. The yes is the lesson, not the typing.

**Fallbacks.**
- Clay is down or the wifi drops: steps 2 and 3 run offline (`line run play champion`). Show step 4 from your own screen.
- A laptop runs slow in step 3: that person reads your `review-1.md` on screen and catches up at step 4.
- Claude Code hits a usage limit: pair up. Do not wait.
- An install or a publish stops on a Clay network error: run the same command again. It takes out the
  half-made object and goes on.
- A credit estimate above 0: stop that run and say so out loud. That is the "read the estimate first" lesson.
- Keep your own finished play open in Clay in a browser tab: it is your backup slide.

**What to rehearse.**
- The full 45 minutes once, timed, from a fresh copy of the kit and a workspace with no "Pina" objects.
- The prompts, typed exactly. Keep them in a text file to paste.
- What you say during the waits: the install (about 1.5 minutes), the reviewer (about 2 minutes) and the
  20 rows in Clay (about 2 minutes).
- The Gate A moment: one question to the room, one answer, then everyone says their own yes.
