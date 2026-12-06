"""Unit tests of the kit: the functions, the play wiring, the settings and the decisions reader.

    python3 -m unittest discover -s tests

Standard library only. The cases of each function are in functions/<id>/cases.csv; `line check`
runs them. These tests cover what cases cannot: odd input types, the Clay code rules, the wiring.
"""
import json
import sys
import tempfile
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "plugins" / "pina-colada" / "lib"))
import pinakit as K  # noqa: E402


class Odd:
    """A context whose inputs are odd types, as a caller can send."""

    def __init__(self, value):
        self.value = value

    def get_input(self, name):
        return self.value


class Broken:
    def get_input(self, name):
        raise RuntimeError("no input")


class Functions(unittest.TestCase):
    def test_every_step_is_clay_safe(self):
        for fid in K.function_ids(ROOT):
            K.step_code(K.function_def(ROOT, fid)["step_path"])  # ASCII, imports json, re, time only

    def test_odd_inputs_give_a_value_never_an_error(self):
        for fid in K.function_ids(ROOT):
            path = K.function_def(ROOT, fid)["step_path"]
            for value in (None, "", " ", 0, 12.5, True, ["a"], {"a": 1}, "éè", "x" * 5000):
                got = K.load_step(path).handler(Odd(value))
                self.assertIsInstance(got, dict, fid)
                self.assertIn(got.get("status"), ("ok", "skip", "review", "pass", "out"), (fid, value, got))

    def test_a_broken_context_gives_a_status(self):
        for fid in K.function_ids(ROOT):
            got = K.load_step(K.function_def(ROOT, fid)["step_path"]).handler(Broken())
            self.assertIn("status", got, fid)

    def test_outputs_match_the_definition(self):
        for fid in K.function_ids(ROOT):
            d = K.function_def(ROOT, fid)
            got = K.run_function(ROOT, fid, {})
            self.assertEqual(set(got), set(d["outputs"]), fid)

    def test_every_function_has_cases(self):
        for fid in K.function_ids(ROOT):
            rows = K.read_csv(ROOT / "functions" / fid / "cases.csv")
            self.assertGreaterEqual(len(rows), 8, "%s: write 8 cases at least" % fid)
            self.assertTrue(any(r.get("expect_status") in ("skip", "review") for r in rows),
                            "%s: write one case that gives skip or review" % fid)

    def test_the_step_rule_refuses_a_bad_import(self):
        with tempfile.TemporaryDirectory() as t:
            p = Path(t) / "step.py"
            p.write_text("import urllib\n\ndef handler(context):\n    return {}\n")
            with self.assertRaises(K.KitError):
                K.step_code(p)
            p.write_text("# café\ndef handler(context):\n    return {}\n", encoding="utf-8")
            with self.assertRaises(K.KitError):
                K.step_code(p)


PLAYS = sorted(p.name for p in (ROOT / "plays").iterdir() if (p / "play.toml").is_file()) if (ROOT / "plays").is_dir() else []
NO_PLAY = "no play built yet: the room builds plays/champion in the workshop"


@unittest.skipUnless(PLAYS, NO_PLAY)
class Play(unittest.TestCase):
    """The wiring of each play the person built. Its answers are checked on the golden rows (line check)."""

    def test_the_play_reads_only_steps_that_ran(self):
        for pid in PLAYS:
            K.play_def(ROOT, pid)

    def test_the_play_calls_no_missing_function(self):
        for pid in PLAYS:
            calls = {s["function"] for s in K.play_def(ROOT, pid)["steps"] if s["kind"] == "call"}
            self.assertLessEqual(calls, set(K.function_ids(ROOT)), pid)

    def test_each_code_step_is_clay_safe(self):
        for pid in PLAYS:
            for st in K.play_def(ROOT, pid)["steps"]:
                if st["kind"] == "code" and st.get("code") != "settings":
                    K.step_code(ROOT / "plays" / pid / st["code"])


@unittest.skipUnless(PLAYS, NO_PLAY)
class PlaySettings(unittest.TestCase):
    def test_settings_code_round_trip(self):
        for pid in PLAYS:
            values = K.settings_values(ROOT, pid)
            code = K.settings_code(values)
            code.encode("ascii")
            scope = {}
            exec(code, scope)
            self.assertEqual(scope["handler"](None), values)


class Settings(unittest.TestCase):
    def test_the_final_rulings_are_read(self):
        self.assertIn("board", str(K.decision_value(ROOT, "mover.side_role_words")))
        self.assertEqual(str(K.decision_value(ROOT, "mover.min_confidence")), "90")

    def test_a_draft_ruling_is_never_read(self):
        with tempfile.TemporaryDirectory() as t:
            (Path(t) / "decisions").mkdir()
            (Path(t) / "decisions" / "x.toml").write_text(
                '[[rulings]]\nkey = "k"\nvalue = 1\nstatus = "draft"\n')
            with self.assertRaises(K.KitError):
                K.decision_value(Path(t), "x.k")


if __name__ == "__main__":
    unittest.main()


def _line():
    import importlib.machinery
    import importlib.util
    path = str(ROOT / "plugins" / "pina-colada" / "bin" / "line")
    loader = importlib.machinery.SourceFileLoader("kitline", path)
    mod = importlib.util.module_from_spec(importlib.util.spec_from_loader("kitline", loader))
    loader.exec_module(mod)
    return mod


class Factory032(unittest.TestCase):
    """Pina Colada 0.29.0 to 0.32.0, lite: the proof page and the short answer check."""

    def test_a_bare_yes_or_pick_is_short(self):
        line = _line()
        for a in ("y", "Yes", "y: the pick", "take the pick", "all", "OK, go with your pick."):
            self.assertTrue(line.is_short(a), a)
        for a in ("Read the rule values from decisions/ as they are: 12 months, confidence 90",
                  "yes, all five functions", None):
            self.assertFalse(line.is_short(a), a)

    def test_the_clay_count_takes_rows_with_no_clay_answer(self):
        line = _line()
        rows = [("r1", "moved MOVED", "moved MOVED", ""), ("r2", "out NO_MOVE", "out NO_MOVE", "out NO_MOVE"),
                ("r3", "review LOW", "review LOW", "out X")]
        self.assertEqual(line.count_clay_right(rows), 1)
        self.assertEqual(line.count_clay_right([(r, e, g, "") for r, e, g, _ in rows]), 0)

    def test_the_proof_page_runs_before_anything_is_in_clay(self):
        import contextlib
        import io
        import shutil
        line = _line()
        with tempfile.TemporaryDirectory() as t:
            kit = Path(t) / "kit"
            shutil.copytree(ROOT, kit, ignore=shutil.ignore_patterns(".git", "out", ".pina", "__pycache__"))
            fid = K.function_ids(kit)[0]
            with contextlib.redirect_stdout(io.StringIO()):
                line.cmd_proof(kit, fid)
            self.assertTrue((kit / "functions" / fid / "proof.md").is_file(), fid)
            self.assertTrue((kit / "out" / "proof" / fid / "proof-page.html").is_file(), fid)

    def test_the_proof_page_speaks_plain_words(self):
        line = _line()
        coded = ["`line run play champion` gave 3 wrong in rows.csv (F4, B16, RV-07); see review-2.md",
                 "Settings: the rule values come from `decisions/`.", "**Are 12 months right?** From golden/expected.csv."]
        for x in coded:
            y = line.plain(x)
            self.assertNotRegex(y, r"\b[A-Z]{1,3}-?\d+\b|\.(md|csv|toml|py)\b|`|\*\*|\bline run\b|decisions/", y)
        asserts = [{"id": "A%d" % n, "result": "unverified", "claim": "claim %d in BUILD.md" % n} for n in range(4)]
        bodies = {"What you must review": "1. **Is 12 months right?**\n", "Risks": "1. A wrong list.\n2. Another.\n"}
        look = line.plain_look([("r", "a", "b", "")], 0, asserts, bodies, [("F1", "x")], [("B16", "m")])
        self.assertEqual(len(look), line.LOOK_MAX)
        self.assertTrue(look[0].startswith("1 of 1 sample rows"), look)
        self.assertFalse(any(re.search(r"\b[A-Z]\d+\b|\.md\b", x) for x in look), look)

    def test_the_proof_page_opens_once_a_build(self):
        import contextlib
        import io
        import os
        import shutil
        line = _line()
        with tempfile.TemporaryDirectory() as t:
            kit = Path(t) / "kit"
            shutil.copytree(ROOT, kit, ignore=shutil.ignore_patterns(".git", "out", ".pina", "__pycache__", "holdout"))
            fid = K.function_ids(kit)[0]
            os.environ["PINA_NO_BROWSER"] = "1"
            try:
                said = []
                for _ in range(2):
                    buf = io.StringIO()
                    with contextlib.redirect_stdout(buf):
                        line.cmd_proof(kit, fid, want_open=True)
                    said.append(buf.getvalue())
            finally:
                os.environ.pop("PINA_NO_BROWSER")
            self.assertIn("opened", said[0])
            self.assertIn("open already", said[1])
            self.assertTrue((kit / "functions" / fid / "proof-detail.md").is_file())
            self.assertNotIn("proof-detail", (kit / "out" / "proof" / fid / "proof-page.html").read_text())

    def _spec_kit(self, t, pid, title, flow, rules):
        import shutil
        kit = Path(t) / "kit"
        shutil.copytree(ROOT, kit, ignore=shutil.ignore_patterns(".git", "out", ".pina", "__pycache__", "holdout"))
        d = kit / "plays" / pid
        d.mkdir(parents=True, exist_ok=True)
        (d / "play.toml").write_text('name = "%s"\n\n[trigger]\ninputs = ["event_id"]\n\n[[steps]]\nid = "status"\n'
                                     'name = "1. Status"\nkind = "code"\nstep = "status.py"\noutputs = ["status", "reason"]\n' % title)
        rule_toml = "".join('\n[[rules]]\nvalue = "%s"\nmeans = "%s"\ntone = "%s"\n' % r for r in rules)
        (d / "BUILD.md").write_text(
            "# %s: the spec sheet\n\n## What it does\n\nFor one row, it says moved, review or out (see `decisions/mover.toml`).\n\n"
            "## How it flows\n\n%s\n\n## What it does not do\n\n- Writes nothing: dry run (`line run play %s`).\n\n"
            "## What you must review\n\n1. **Is 12 months right?** Our default: yes, from golden/expected.csv (F4).\n\n"
            "## Cost and dates\n\n- 0 credits.\n\n## Risks\n\n1. A wrong title list sends buyers out (B16).\n\nData check: blanks.\n\n"
            "## For the agent (full spec)\n\n```toml contract\nbuild = \"%s\"\nkind = \"play\"\ncredits = { data = 0, action = 0 }\n%s\n"
            "[[assertions]]\nid = \"C1\"\nclaim = \"Each row in rows.csv gives its answer (A3)\"\nkind = \"golden\"\nbar = \"all\"\n"
            "result = \"unverified\"\nreason = \"not run\"\n```\n"
            % (title, "\n".join("%d. %s" % (i, x) for i, x in enumerate(flow, 1)), pid, pid, rule_toml))
        return kit

    def _visible(self, page):
        body = re.sub(r"<style>.*?</style>", "", page, flags=re.S)
        return re.sub(r"<[^>]+>", " ", body)

    def test_the_spec_page_builds_from_the_play_spec_sheet(self):
        import contextlib
        import io
        line = _line()
        cases = [("champion", "Champion play", ["The row: one job change.", "Settings: from `decisions/`.",
                  "The person: Clean LinkedIn URL.", "The move: Move check.", "The status: moved, review or out."],
                  [("12 months", "A move older than this is out.", ""), ("Side roles", "Not a move.", "out")]),
                 ("promoted", "Promoted play", ["The row: a title change at a customer.",
                  "The level: Title level check (`functions/title_level/step.py`).", "The status: promoted or out."],
                  [("Same customer", "Only a new title at the same company counts.", "ok")])]
        for pid, title, flow, rules in cases:
            with tempfile.TemporaryDirectory() as t:
                kit = self._spec_kit(t, pid, title, flow, rules)
                with contextlib.redirect_stdout(io.StringIO()):
                    line.cmd_spec(kit, pid)
                page = (kit / "out" / "spec" / pid / "spec-page.html").read_text()
                text = self._visible(page)
                self.assertIn(title, text)
                self.assertEqual(page.count("<p class=\"n\">Step "), len(flow), pid)
                self.assertEqual(page.count("class=\"val "), len(rules), pid)
                self.assertIn("The spec, the one page I say yes to", text)
                self.assertNotRegex(text, r"\b[A-Z]{1,3}-?\d+\b|\.(md|csv|toml|py)\b|`|\*\*|\bline run\b|decisions/")
                self.assertNotIn("http", page)
                if pid == "champion":
                    self.assertIn("10 moved", text)
                    self.assertIn("6 out", text)
                else:
                    self.assertNotIn("10 moved", text)
                gate = dict((r, v) for r, v, _ in line.gate_a(kit, kit / "plays" / pid, "play", line.state(kit / "plays" / pid)))
                self.assertEqual(gate.get("A20"), "PASS", pid)

    def test_the_pages_carry_the_brand_inside_them(self):
        import contextlib
        import io
        import shutil
        line = _line()
        with tempfile.TemporaryDirectory() as t:
            kit = self._spec_kit(t, "promoted", "Promoted play", ["The row.", "The level.", "The status."],
                                 [("Same customer", "Only the same company.", "")])
            with contextlib.redirect_stdout(io.StringIO()):
                line.cmd_spec(kit, "promoted")
            page = (kit / "out" / "spec" / "promoted" / "spec-page.html").read_text()
            self.assertEqual(page.count("src:url(data:font/woff2;base64,"), 3)
            self.assertEqual(page.count("<img class=\"clay\" src=\"data:image/png;base64,"), 1)
            self.assertEqual(page.count("<img class=\"lockup\" src=\"data:image/png;base64,"), 1)
            self.assertNotRegex(page, r"(src|href)=\"https?:|url\(\"?https?:|<link ")
            shutil.rmtree(kit / "brand")
            with contextlib.redirect_stdout(io.StringIO()):
                line.cmd_spec(kit, "promoted")
            bare = (kit / "out" / "spec" / "promoted" / "spec-page.html").read_text()
            self.assertNotIn("<img", bare)
            self.assertNotIn("@font-face", bare)
            self.assertIn("Promoted play", bare)

    def test_the_spec_page_opens_once_a_build(self):
        import contextlib
        import io
        import os
        line = _line()
        with tempfile.TemporaryDirectory() as t:
            kit = self._spec_kit(t, "promoted", "Promoted play", ["The row.", "The level.", "The status."],
                                 [("Same customer", "Only the same company.", "")])
            os.environ["PINA_NO_BROWSER"] = "1"
            try:
                said = []
                for _ in range(2):
                    buf = io.StringIO()
                    with contextlib.redirect_stdout(buf):
                        line.cmd_spec(kit, "promoted", want_open=True)
                    said.append(buf.getvalue())
            finally:
                os.environ.pop("PINA_NO_BROWSER")
            self.assertIn("opened", said[0])
            self.assertIn("open already", said[1])

    def test_gate_a_wants_the_rule_values_of_a_play(self):
        line = _line()
        self.assertTrue(line.rule_gaps({}))
        self.assertTrue(line.rule_gaps({"rules": [{"value": "(a value)", "means": "(what it decides)"}]}))
        self.assertEqual(line.rule_gaps({"rules": [{"value": "90", "means": "Below it goes to review.", "tone": ""}]}), "")

    def test_a_publish_yes_names_what_goes_live(self):
        line = _line()
        self.assertTrue(line.names_build("yes, publish the Champion play", "champion", "Champion play"))
        self.assertTrue(line.names_build("yes, put title check live", "title_check", "Title check"))
        for w in ("ok, go on", "yes, publish it, looks good", "yes"):
            self.assertFalse(line.names_build(w, "champion", "Champion play"), w)

    def test_the_workspace_is_named_in_the_answer(self):
        import importlib.machinery
        import importlib.util
        path = str(ROOT / "plugins" / "pina-colada" / "bin" / "pina-clay")
        loader = importlib.machinery.SourceFileLoader("kitpinaclay", path)
        pc = importlib.util.module_from_spec(importlib.util.spec_from_loader("kitpinaclay", loader))
        loader.exec_module(pc)
        for w in ("yes, 4242001 is mine", "Yes, Tallywise Sandbox is my own workspace"):
            self.assertTrue(pc.names_workspace(w, "4242001", "Tallywise Sandbox"), w)
        for w in ("yes, publish it, looks good", "yes it's mine, go", "42420010 is mine"):
            self.assertFalse(pc.names_workspace(w, "4242001", "Tallywise Sandbox"), w)
        self.assertIn("/workspaces/4242001/", pc.link("4242001", "wf_x"))

    def test_every_expected_column_is_compared(self):
        got = {"status": "ok", "reason": "KEY", "dup_key": "acme logistics", "email": ""}
        want = {"event_id": "R1", "expected_status": "ok", "expected_reason": "KEY",
                "expected_dup_key": "acme logistics", "expected_email": "", "why": "a note"}
        self.assertEqual(K.expected_misses(got, want), [])
        want["expected_dup_key"] = "acme"
        self.assertEqual(K.expected_misses(got, want), [("dup_key", "acme logistics", "acme")])

    def test_duplicates_are_marked_across_rows(self):
        line = _line()
        rows = [{"event_id": "1", "k": "Acme Logistics"}, {"event_id": "2", "k": "acme  logistics"},
                {"event_id": "3", "k": ""}, {"event_id": "4", "k": "Zeewind"}]
        marks = [(r["dup_mark"], r["dup_of"]) for r in line.mark_duplicates(rows, "k")]
        self.assertEqual(marks, [("keeper", ""), ("duplicate", "1"), ("no key", ""), ("keeper", "")])

    def test_status_says_live_in_clay_after_both_yeses(self):
        import contextlib
        import io
        line = _line()
        with tempfile.TemporaryDirectory() as t:
            kit = self._spec_kit(t, "promoted", "Promoted play", ["The row.", "The level.", "The status."],
                                 [("Same customer", "Only the same company.", "")])
            d = kit / "plays" / "promoted"
            yes = {"by": "Alex Test", "words": "yes", "at": "2026-12-07", "claims": "x"}
            line.save(d, {"station": "publish", "yes": {"A": yes, "B": yes}, "objects": [], "kind": "play"})
            def said():
                buf = io.StringIO()
                with contextlib.redirect_stdout(buf):
                    line.cmd_status(kit, "promoted")
                return buf.getvalue()
            self.assertNotIn("Live in Clay", said())
            (kit / ".pina").mkdir()
            (kit / ".pina" / "state.json").write_text(json.dumps(
                {"workspace": "4242001", "functions": {}, "plays": {"promoted": {"workflow": "wf_abc", "name": "x"}}}))
            out = said()
            self.assertIn("Live in Clay (workspace 4242001)", out)
            self.assertIn("/workspaces/4242001/terracotta/tc-workflows/wf_abc", out)

    def test_gate_a_wants_the_names_and_outputs_clay_needs(self):
        line = _line()
        good = {"name": "Champion", "steps": [{"id": "s", "name": "0. Settings", "kind": "code"},
                                              {"id": "status", "name": "9. Status", "kind": "code",
                                               "outputs": ["status", "reason"]}]}
        self.assertEqual(line.play_toml_gaps(good), [])
        bad = {"steps": [{"id": "s", "kind": "code"}, {"id": "status", "kind": "code"}]}
        self.assertEqual(len(line.play_toml_gaps(bad)), 3)

    def test_a_play_of_its_own_is_scored_on_its_own_rows(self):
        with tempfile.TemporaryDirectory() as t:
            root = Path(t)
            (root / "plays" / "promoted").mkdir(parents=True)
            self.assertEqual(K.play_rows(root, "promoted"),
                             (root / "data" / "job_changes.csv", root / "golden" / "expected.csv"))
            for f in ("rows.csv", "expected.csv"):
                (root / "plays" / "promoted" / f).write_text("event_id\n")
            self.assertEqual(K.play_rows(root, "promoted"),
                             (root / "plays" / "promoted" / "rows.csv", root / "plays" / "promoted" / "expected.csv"))
            self.assertEqual(K.play_rows(root, "champion")[1], root / "golden" / "expected.csv")

    def test_the_proof_rows_of_a_function_match_its_cases(self):
        line = _line()
        for fid in K.function_ids(ROOT):
            rows = line.proof_rows(ROOT, ROOT / "functions" / fid, "function")
            self.assertTrue(rows, fid)
            self.assertTrue(all(e.split() == g.split() for _, e, g, _ in rows), fid)
