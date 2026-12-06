"""pinakit: the shared reader of a kit repo, for `line` and `pina-clay`. Standard library only.

A kit repo holds:
  functions/<id>/function.toml   the definition: name, job, inputs, outputs
  functions/<id>/step.py         the Clay code step, word for word (handler(context))
  functions/<id>/cases.csv       made up cases: the inputs, then expect_<output> columns
  plays/<id>/play.toml           the trigger fields and the steps, in order
  plays/<id>/settings.toml       where each setting comes from (decisions/ or a fixed value)
  plays/<id>/<code>.py           the play's own code steps
  decisions/<file>.toml          [[rulings]] with key, value, status ("final" to be read)

The same step.py runs here (with a fake context) and in Clay, so an offline pass is a pass of
the very code Clay runs.
"""
import csv
import importlib.util
import json
import os
import sys
from pathlib import Path

try:
    import tomllib
except ModuleNotFoundError:  # Python 3.10 or older
    sys.exit("Python 3.11 or newer is needed (it reads TOML). Run: python3 --version")


class KitError(Exception):
    pass


def find_root(start=None):
    """The kit repo: the nearest folder upward that holds functions/ or plays/."""
    here = Path(start or os.getcwd()).resolve()
    for d in [here] + list(here.parents):
        if (d / "functions").is_dir() or (d / "plays").is_dir():
            return d
    raise KitError("no kit repo here: run this inside the workshop folder (it has functions/ and plays/)")


def load_toml(path):
    with open(path, "rb") as f:
        return tomllib.load(f)


def read_csv(path):
    with open(path, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


# --- functions -------------------------------------------------------------------------------

def function_ids(root):
    return sorted(p.name for p in (root / "functions").iterdir() if (p / "function.toml").is_file())


def function_def(root, fid):
    path = root / "functions" / fid / "function.toml"
    if not path.is_file():
        raise KitError("no function %r: expected %s" % (fid, path))
    d = load_toml(path)
    d["id"] = fid
    d["step_path"] = root / "functions" / fid / d.get("step", "step.py")
    for key in ("name", "job", "inputs", "outputs"):
        if key not in d:
            raise KitError("functions/%s/function.toml has no %s" % (fid, key))
    return d


def step_code(path):
    text = Path(path).read_text(encoding="utf-8")
    bad = [i + 1 for i, line in enumerate(text.splitlines()) if any(ord(c) > 127 for c in line)]
    if bad:
        raise KitError("%s: Clay code steps must be plain ASCII; lines %s are not" % (path, bad[:5]))
    for line in text.splitlines():
        s = line.strip()
        if (s.startswith("import ") or s.startswith("from ")) and not s.split()[1].split(".")[0] in ("json", "re", "time"):
            raise KitError("%s: a Clay code step imports only json, re and time, not %r" % (path, s))
    return text


_loaded = {}


def load_step(path):
    path = Path(path).resolve()
    if path not in _loaded:
        step_code(path)
        spec = importlib.util.spec_from_file_location("step_%d" % len(_loaded), path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        if not callable(getattr(mod, "handler", None)):
            raise KitError("%s has no handler(context)" % path)
        _loaded[path] = mod
    return _loaded[path]


def expected_misses(got, want):
    """Each expected_<column> of a row that the answer does not match: (column, got, want).
    Every column expected.csv names with the expected_ prefix is checked, not only status and reason."""
    out = []
    for k, v in (want or {}).items():
        if k and k.startswith("expected_"):
            col = k[len("expected_"):]
            g = got.get(col)
            g = "" if g is None else str(g)
            if g != str(v or ""):
                out.append((col, g, str(v or "")))
    return out


class FakeContext:
    """What a Clay code step sees: get_input(name). A missing input reads None, as in Clay."""

    def __init__(self, inputs):
        self.inputs = dict(inputs)

    def get_input(self, name):
        return self.inputs.get(name)


def run_step(path, inputs):
    return load_step(path).handler(FakeContext(inputs))


def run_function(root, fid, inputs):
    return run_step(function_def(root, fid)["step_path"], inputs)


# --- decisions and settings --------------------------------------------------------------------

def decision_value(root, ref):
    """`mover.side_role_words` -> the value of the final ruling with that key in decisions/mover.toml."""
    fname, _, key = ref.partition(".")
    path = root / "decisions" / (fname + ".toml")
    if not path.is_file():
        raise KitError("settings: no decisions file %s" % path)
    hits = [r for r in load_toml(path).get("rulings", []) if r.get("key") == key]
    if not hits:
        raise KitError("settings: no ruling with key %r in %s" % (key, path))
    final = [r for r in hits if r.get("status") == "final"]
    if len(final) != 1:
        raise KitError("settings: %s needs one final ruling with key %r; found %d final of %d (a draft or "
                       "superseded value is never read)" % (path.name, key, len(final), len(hits)))
    return final[0]["value"]


def as_text(value):
    if isinstance(value, list):
        return ", ".join(str(v) for v in value)
    return str(value)


def settings_values(root, pid):
    path = root / "plays" / pid / "settings.toml"
    s = load_toml(path) if path.is_file() else {}
    out = {k: as_text(decision_value(root, ref)) for k, ref in s.get("from_decisions", {}).items()}
    out.update({k: as_text(v) for k, v in s.get("fixed", {}).items()})
    return out


def settings_code(values):
    """The 0. Settings code step: the values written in, plain ASCII."""
    blob = json.dumps(values, ensure_ascii=True, sort_keys=True)
    return ('"""PLAY STEP: 0. Settings. Written by the generator from decisions/ and settings.toml.\n'
            'Do not edit in Clay: change the decision, then run the generator again."""\n'
            "import json\n\nSETTINGS = json.loads(%r)\n\n\ndef handler(context):\n    return dict(SETTINGS)\n" % blob)


# --- plays ------------------------------------------------------------------------------------

def play_def(root, pid):
    path = root / "plays" / pid / "play.toml"
    if not path.is_file():
        raise KitError("no play %r: expected %s" % (pid, path))
    d = load_toml(path)
    d["id"] = pid
    ids = set()
    for st in d.get("steps", []):
        if st["id"] in ids:
            raise KitError("play %s: step id %r twice" % (pid, st["id"]))
        for ref in (st.get("inputs") or {}).values():
            src = ref.split(".", 1)[0]
            if src != "trigger" and src not in ids:
                raise KitError("play %s, step %s: input %r reads a step that has not run yet" % (pid, st["id"], ref))
            if src == "trigger" and ref.split(".", 1)[1] not in d["trigger"]["inputs"]:
                raise KitError("play %s, step %s: %r is not a trigger field" % (pid, st["id"], ref))
        if st["kind"] == "call":
            fdef = function_def(root, st["function"])
            missing = set(st.get("inputs") or {}) - set(fdef["inputs"])
            if missing:
                raise KitError("play %s, step %s: %s is not an input of %s" % (pid, st["id"], sorted(missing), st["function"]))
        ids.add(st["id"])
    return d


def resolve(ref, row, outs):
    src, _, field = ref.partition(".")
    if src == "trigger":
        return row.get(field, "")
    return (outs.get(src) or {}).get(field, "")


def run_play(root, pid, row):
    """One row through the play, offline: every step's answer, in order."""
    d = play_def(root, pid)
    outs = {}
    for st in d["steps"]:
        inputs = {k: resolve(ref, row, outs) for k, ref in (st.get("inputs") or {}).items()}
        if st["kind"] == "call":
            outs[st["id"]] = run_function(root, st["function"], inputs)
        elif st["code"] == "settings":
            outs[st["id"]] = settings_values(root, pid)
        else:
            outs[st["id"]] = run_step(root / "plays" / pid / st["code"], inputs)
    return outs


def play_rows(root, pid):
    """(rows csv, expected csv) a play is scored on: its own plays/<id>/rows.csv and expected.csv when
    both exist (a play of the person's own), else the Champion rows, data/job_changes.csv and
    golden/expected.csv."""
    d = Path(root) / "plays" / pid
    if (d / "rows.csv").is_file() and (d / "expected.csv").is_file():
        return d / "rows.csv", d / "expected.csv"
    return Path(root) / "data" / "job_changes.csv", Path(root) / "golden" / "expected.csv"


def final_step(root, pid):
    return play_def(root, pid)["steps"][-1]["id"]
