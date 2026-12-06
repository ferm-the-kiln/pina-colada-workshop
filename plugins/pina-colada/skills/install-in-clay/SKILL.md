---
name: install-in-clay
description: Put the kit's five functions, and later the play the person built, into the person's own Clay workspace, test them there, and take them out again. Use for "install in Clay", "put the functions in my workspace", "run the play in Clay", or "clean up Clay".
---

# Install the kit in Clay

1. Run `pina-clay whoami`. Show the workspace id and name. Ask: "Is workspace <id> (<name>) your own, not a client's? Name it in your answer." Record their words with `pina-clay mine --workspace <id> --words "<their words>"`: it refuses words that do not name the workspace, and every write waits for it.
   A yes to another question is not this answer.
2. Say the cost: every step is code, so 0 data credits and 0 actions a run. The script checks the estimate
   before each test and stops on anything above 0.
3. Run `pina-clay install --functions --workspace <id>`. It takes about 70 seconds. It makes, for each
   function, a workflow "Pina build: <name>" (the test bench) and the function "Pina: <name>".
   A play goes in later, after its Publish Approval: `pina-clay install --only <play id> --workspace <id>`
   makes the workflow "Pina play: <name>" (a draft).
4. When the person asks for the tests in Clay: `pina-clay test functions --workspace <id>` (about 5 minutes),
   and for a play in Clay `pina-clay test play --play <play id> --workspace <id>` (about 2 minutes).
   Each must say every case and every row is right.
5. Show the person the play in Clay: give the link `pina-clay status` prints under the play.
6. After a change to a build's files or to `decisions/`: `pina-clay update --only <build id> --workspace <id>`.
   Install skips what is already made, so a change reaches Clay only through update.
7. To take it out: `pina-clay clean --workspace <id>` shows the list; `--yes` deletes it. `--only <build id>`
   takes out one build. It deletes only what `.pina/state.json` lists. Clay lets only a workspace admin
   delete a workflow: if a delete is refused, the script says so and keeps the object on its list.

If a run stops half way (an approval, a Clay error, a lost network), fix the cause and run the same command
again: it takes out the half-made object and makes it again. If Clay asks for an approval, show the person
the message; they approve it in Clay first.
