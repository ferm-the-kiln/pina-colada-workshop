# Run of show: the 60 minute build

For the host. The talk (20 to 30 minutes, the deck) comes first. This hour is hands-on.
With 40 to 50 minutes, use `RUN-OF-SHOW-45.md`.
The room builds the Champion play from the five functions in Claude Code; the host builds the same play on
the big screen. Measured times are in `RUN-OF-SHOW-45.md`.

## Before the day

| When | What |
|---|---|
| A week before | Send the landing page link. It shows the one line to paste and the pre-work: set-up done, `CHECK: PASS`, signed in to Clay |
| A week before | Ask each person to check their Clay plan has workflows and functions, or to start a trial |
| A day before | On your own laptop and workspace: the set-up from zero, then the whole play build. Time it |
| A day before | Screenshot the Clay screens you will show: a function, the play canvas, a run |
| 15 minutes before | Terminal in large font, Clay open, `workshop/STEPS.md` on the second screen. Notifications off |

## Minute by minute

| Min | Step | The room does | You show |
|---|---|---|---|
| 0 to 5 | 0. Look around | `bin/check`, `line status` | The kit map: functions, `plays/README.md`, decisions, golden, holdout |
| 5 to 12 | 1. The building blocks | "Install the five functions in my Clay workspace."; say yes to their own workspace | One function in Clay: Rules and Answer, the code word for word. Read the 0 credit estimate out loud |
| 12 to 25 | 2. Say the play you want | `/pina-colada:play` and one sentence: the play they want; six questions (`y` takes the pick); read the human part; say yes | Answer one question off-path ("make it 6 months"): the Later line names the 5 rows it would change. Gate A on screen |
| 25 to 35 | 3. Build and verify | "Next station" | `play.toml`: one call per function. The reviewer's `review-1.md` |
| 35 to 45 | 4. Publish | Gate B; the yes; the play into Clay and the 20 rows run there | The play canvas in Clay, its 20 runs, 0 credits |
| 45 to 50 | 5. The results | Open a moved, a review and an out run in Clay | Which step decided each one |
| 50 to 57 | Stretch | Change one decision (`decisions/mover.toml`, 12 months to 6), `bin/check`, then `pina-clay update --only champion` and `pina-clay test play` | Five rows change: the rules live in `decisions/` |
| 57 to 60 | Close | `pina-clay clean` (dry list first) | The four steps on one line: spec, yes, build and test, yes |

## Cut list when you run late

1. Cut the stretch. Show it yourself in 2 minutes.
2. Step 5 becomes host only: you open the three runs, the room watches.
3. Never cut the yes at Gate A: it is the lesson.

## Fallbacks

| What fails | Fallback |
|---|---|
| Claude Code will not sign in, or hits a usage limit | Pair with a neighbor |
| No Clay plan with functions | Do steps 0, 2 and 3 offline: they need no Clay. Watch steps 1 and 4 on the big screen |
| `clay login` fails on the venue wifi | Phone hotspot, or pair |
| A Clay call says "approval required" | The person approves it in Clay, then runs the same command again |
| A Clay run shows a credit estimate above 0 | Do not run it. Say so out loud: that is the "read the estimate first" lesson |
| The room's laptops fail `bin/check` | `python3 --version` must be 3.11 or newer |
