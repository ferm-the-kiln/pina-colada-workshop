---
name: build-function
description: Build one new Clay function with the Pina Colada factory, lite, from idea to tested in Clay. Use when the person says "build a function", "make a new function", "next station",. Not for a play: the play skill builds the Champion play.
---

# Build one function

Work from the kit folder (it holds `functions/` and `plays/`). If `line` is not found, use `bin/line`;
the same for `pina-clay`.

## 1. Spec (station: spec)

1. Ask what the function must do, in one sentence with no "and". Give your pick.
2. Run `line new function <id>`. The id is lower case with underscores, for example `clean_phone`.
3. Fill `functions/<id>/BUILD.md`. Ask one question at a time, each with your pick. Write each answer as
   the full rule the person took, never a bare yes (Gate A check A17). Keep the human part
   under 300 words: what it does, how it flows (5 to 8 steps), what it does not do, what to review,
   cost, risks and the `Data check:` line.
4. Write the rules table and at least three success checks in the contract block.
5. Run `line gate A <id>`. Fix every FAIL line. Show the person the human part.
6. When the person says yes, record their own words:
   `line approve <id> A --by "<name>" --words "<their words>"`, then `line move <id> build`.

## 2. Build (station: build)

1. Write `functions/<id>/cases.csv` first: one row per rule, plus blank and odd inputs. 8 rows at least,
   and one of them gives skip or review: `bin/check` refuses fewer.
2. Write `functions/<id>/step.py`: `handler(context)`, `context.get_input("<name>")`, imports json, re and
   time only, plain ASCII. A refusal is a value (`status`, `reason`), never an exception.
3. Write `functions/<id>/function.toml`: the inputs and outputs, matching the step.
4. Run `line run function <id>` until every case is right.

## 3. Verify (station: verify)

1. Run `line move <id> verify`. It runs `bin/check`; every line must pass.
2. Run `line mechanical <id>`. Fix each fail and run it again until it says `RESULT: pass`. No review
   round starts before a pass.
3. Start the `reviewer` agent. Give it only the build id and the path of `BUILD.md`. Never give it your notes.
4. Answer each finding in `functions/<id>/build-1.md`, one table row each: `| F1 | fixed | ... |` or
   `| F1 | kept | why |`. After a fix, run `line mechanical <id>` again.

5. In `BUILD.md`, set each success check you ran to `result = "passed"` with an `evidence` line (the command
   and the count). Gate B needs one script check passed.
6. Run `line proof <id> --open` (it opens the page once a build). Show the person the counts and "Take a look at these", in its plain words. Gate B check
   B17 needs it current.

## 4. Publish (station: publish)

1. Run `line move <id> publish`, then `line gate B <id>` and show it. B15 needs a passed mechanical check of this very draft; B16 needs
   the newest review to name it. Get the person's yes, in words that name the function ("yes, publish
   Clean Phone"); record it with `line approve <id> B ...`, which refuses a yes that names nothing.
2. Ask which workspace. Run `pina-clay whoami` and show the answer. Ask: "Is workspace <id> (<name>) your own, not a client's? Name it in your answer." Record their words with `pina-clay mine --workspace <id> --words "<their words>"`: it refuses words that do not name the workspace, and every write waits for it.
3. Say the cost: 0 data credits and 0 actions. Run `pina-clay install --only <id> --workspace <ws>`.
4. Run `pina-clay test functions --only <id> --workspace <ws>`. Every case must be right in Clay too.
5. Run `line move <id> close`. After a later change to the build: `pina-clay update --only <id> --workspace <ws>`.

## 5. Close

List what the build made in Clay (`line clean <id>`). Ask if the person keeps it. To remove it:
`pina-clay clean --only <id> --workspace <ws>` (a dry list), then with `--yes`. A play that calls the
function goes too; `pina-clay install` puts it back. Run `line move <id> done`.
