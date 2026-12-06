# plays/

A play is a workflow that calls functions and decides one status (the dish). The five functions in
`functions/` are its building blocks.

## The play you build in the workshop: champion

**The job:** for one job change of a past buyer, decide moved, review or out.

**The building blocks:** Clean LinkedIn URL (the person), Clean Domain and Clean Company Name (the old and
the new company), Move check (a real, recent move?) and Title check (does the new title still buy?).

**The rows:** one row of `data/job_changes.csv` starts one run. Its columns are the trigger inputs.

**The success check:** `golden/expected.csv` says the status and the reason that each of the 20 sample rows
must give. The bar is 20 of 20.

**The rule values:** the play reads them from `decisions/` (`mover.toml` and `champion.toml`) through a
Settings step, so no rule value is typed into the play.

Start it in Claude Code with the kit's play skill, in your own words:
`/pina-colada:play I want a play that tells my reps when a past buyer changes jobs`. The skill asks six
questions, each with a pick (`y` takes it), writes the spec sheet and asks for your yes. Then the same
stations as a function: build, verify, Gate B and the publish.

**The guard:** each pick is the play the 20 sample rows prove. An answer that would change a sample row, or
needs a step the five functions do not have, goes on a "Later" list in the spec sheet with the rows it would
change, and the build keeps the pick. So every answer ends on a play that passes 20 of 20. The files of a play:

| File | What |
|---|---|
| `BUILD.md` | The spec sheet |
| `play.toml` | The trigger inputs and the steps in order: a Settings code step, one call step per function, a Status code step |
| `settings.toml` | Where each setting comes from: a key in `decisions/`, or a fixed value |
| `status.py` | The Status code step: the play's own rule. `handler(context)`, the same code rules as a function's step |

Offline: `line run play champion --rows data/job_changes.csv --expected golden/expected.csv`.
In Clay, after the Publish Approval: `pina-clay install --only champion --workspace <ws>`, then
`pina-clay test play --workspace <ws>`.
