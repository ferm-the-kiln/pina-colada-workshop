# Set-up: steps for Claude Code

A person pasted the line "<this repo> set this up". The set-up has two parts. Part 1 runs in the session where
the line was pasted, from any folder. Part 2 runs in a new session opened in the kit folder, when the person
says "finish the set-up". Do the steps in order. Each step is plain and safe to read.

Before step 1, tell the person in three short sentences who they are in this kit, from `COMPANY.md`
(read it from GitHub if the kit is not copied yet):

"In this kit you are Tallywise, a made up company that sells accounts payable software. You already have
your customers and their champions, and you watch those champions for one signal: a job change. Together
we build the Champion play, which says moved, review or out for each job change; after that you can try
your own use case."

Rules for every step:

- Show the person each command before it runs, in one short line that says what it does.
- Write only inside the kit folder `~/pina-colada-workshop`, with three named exceptions: step 3 adds two
  Claude Code plugins (Claude Code keeps them, and the two plugin sources, in its own settings folder),
  step 6 installs the `clay` program with Clay's own installer, and step 7's `clay login` keeps the Clay
  sign-in in Clay's own config folder. Say so when you reach them.
- Never pipe a download into a shell. Never use sudo. Never edit the person's shell files (`.zshrc`,
  `.bashrc`, `.profile`). Never change a file outside the kit folder except as named above.
- From step 3 on, start every command of part 1 with `cd ~/pina-colada-workshop && `: a session opened in
  another folder does not keep a `cd` from one command to the next.
- When a step fails, stop. Tell the person what failed and the one thing to do. Do not guess a fix.

## Part 1: in the session where the line was pasted

### 1. Check the tools

```
git --version
python3 --version
```

Python must be 3.11 or newer. If git or Python is missing or too old, stop and tell the person to install it.
On a Mac, `xcode-select --install` gives git, and the installer from python.org gives a new Python (the python3
that comes with Apple's tools is often 3.9, which is too old). Do not install them yourself.

### 2. Copy the kit

If `~/pina-colada-workshop` exists, ask the person before you touch it. Else:

```
git clone https://github.com/ferm-the-kiln/pina-colada-workshop ~/pina-colada-workshop
```

### 3. Add the two plugins

The kit plugin (the factory) and the Clay plugin (Clay's own skills). Both go in with local scope: they load
only in the kit folder. The kit plugin comes from the copy you just made, so nothing is fetched twice.

```
cd ~/pina-colada-workshop && claude plugin marketplace add ~/pina-colada-workshop
cd ~/pina-colada-workshop && claude plugin install pina-colada@pina-colada-workshop --scope local
cd ~/pina-colada-workshop && claude plugin marketplace add clay-run/agent-plugins
cd ~/pina-colada-workshop && claude plugin install clay@clay-plugins --scope local
```

### 4. Test the kit, offline

```
cd ~/pina-colada-workshop && bin/check
```

It must end with `CHECK: PASS`. It runs every function on its cases (and a play on the sample rows, once one is built), on this
laptop. It needs no Clay sign-in and spends nothing.

### 5. Hand over to the person

Say this, word for word:

"Part 1 is done. Now quit this session (type `/exit`). In your terminal, run
`cd ~/pina-colada-workshop && claude`. Say yes to the folder trust screen. Then type: finish the set-up."

Stop here. Part 2 needs the plugins and the kit rules, which load only in a session opened in the kit folder.

## Part 2: in the kit folder, when the person says "finish the set-up"

### 6. Install the Clay program

Check first: `clay --version`, then `~/.local/bin/clay --version`. If either prints a version, go to step 7.

Else run the Clay plugin's `cli-setup` skill. It runs Clay's own installer script from the Clay plugin, which
puts the `clay` program in `~/.local/bin`. Tell the person that before it runs. If the skill offers to add a
PATH line to a shell file, say no: the kit finds `~/.local/bin/clay` by itself. Tell the person once: "Add
~/.local/bin to your PATH when you have a minute."

### 7. Sign in to Clay

1. Ask the person to run `! clay login` in this session (or `! ~/.local/bin/clay login` if `clay` is not on
   PATH). A browser opens: they sign in to Clay.
2. Run `bin/pina-clay whoami` and show the workspace id and name.
3. Ask: "Is this your own workspace, not a client's?" If it is the wrong one, they run `! clay login` again.

Then say: "Set-up done. You are Tallywise: `COMPANY.md` is the one screen to read before the workshop.
At the workshop we start with `workshop/STEPS.md`."

Do not run `pina-clay install` during the set-up. It writes to the person's Clay workspace: it waits for the
workshop, and for the person's yes.
