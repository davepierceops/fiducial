"""#453/#454: local emitted-hook contracts from emitted-hook-fixes.md.

Real emitters, adopter, Python subprocesses and disposable git repositories;
synthetic harness payloads only. Actual harness dispatch/trust is deferred to
fresh-session adoption probes (release gap: deferred). No external services,
browser behavior or production SLO claim is involved in these local checks.
"""
import json
import shlex
import shutil
import subprocess
import sys
import unittest

from rulestore.emit import targets
from tests.helpers import BIN_DIR, base_env, commit, git, make_repo, temp_dir, write
from tests.test_adopt import ADOPT, dump, tree_bytes
from tests.test_emit_codex import store_inputs


class TestCodexDenyArgv(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.fixture = unittest.TestCase()
        cls.repo = make_repo(cls.fixture)
        cls.env = base_env()
        emitted = targets()["codex"].emit(store_inputs(BIN_DIR.parent))
        for name, content in emitted.files.items():
            write(cls.repo, name, content)
        cls.denies = []
        for entry in json.loads(emitted.files[".codex/hooks.json"])["hooks"]["PreToolUse"]:
            for hook in entry["hooks"]:
                if " deny " in hook["command"]:
                    cls.denies.append((hook["command"], json.loads(shlex.split(hook["command"])[-1])))

    @classmethod
    def tearDownClass(cls):
        cls.fixture.doCleanups()

    def invoke(self, hook, tool, args):
        return subprocess.run(hook, shell=True, cwd=self.repo, env=self.env,
                              input=json.dumps({"tool_name": tool, "tool_input": args,
                                                "cwd": str(self.repo)}),
                              text=True, capture_output=True, timeout=10)

    def test_denied_commands_keep_policy_refusal_across_shell_tools_fields_and_argv(self):
        # Representatives of the real credential, production and force-push
        # deny rows. None of these commands is executed; only hook stdin is used.
        cases = (("printenv", "Bash(printenv*)"),
                 ("terraform apply", "Bash(terraform apply*)"),
                 ("git push origin main --force", "Bash(git push * --force*)"))
        for command, pattern in cases:
            hook = next(h for h, patterns in self.denies if pattern in patterns)
            forms = (command, shlex.split(command), ["bash", "-lc", command],
                     ["/bin/sh", "-c", command])
            for tool in ("Bash", "exec_command", "shell", "shell_command"):
                for field in ("command", "cmd"):
                    for form in forms:
                        with self.subTest(command=command, tool=tool, field=field, form=form):
                            proc = self.invoke(hook, tool, {field: form})
                            self.assertEqual(proc.returncode, 2, proc.stderr)
                            self.assertIn("denied by " + pattern, proc.stderr)
                            self.assertNotIn("Traceback", proc.stderr)

    def test_allowed_missing_and_unrelated_tool_controls(self):
        for hook, _ in self.denies:
            for tool in ("Bash", "exec_command", "shell", "shell_command"):
                for field in ("command", "cmd"):
                    for command in ("terraform plan", ["git", "status"],
                                    ["bash", "-lc", "git push origin main"],
                                    ["/bin/sh", "-c", "printf safe"]):
                        with self.subTest(tool=tool, field=field, command=command):
                            proc = self.invoke(hook, tool, {field: command})
                            self.assertEqual(proc.returncode, 0, proc.stderr)
            for tool, args in (("exec_command", {}), ("exec_command", []),
                               ("Write", {"command": ["bash", "-lc", "terraform apply"]})):
                with self.subTest(tool=tool, args=args):
                    proc = self.invoke(hook, tool, args)
                    self.assertEqual(proc.returncode, 0, proc.stderr)

    def test_malformed_command_values_refuse_without_traceback(self):
        hook, _ = self.denies[0]
        for value in (7, {"unexpected": "value"}, ["bash", None]):
            with self.subTest(value=value):
                proc = self.invoke(hook, "exec_command", {"cmd": value})
                self.assertEqual(proc.returncode, 2, proc.stderr)
                self.assertNotIn("Traceback", proc.stderr)


class TestAdoptedHookBytecode(unittest.TestCase):
    def test_every_emitted_python_entrypoint_preserves_clean_adopter_without_caller_suppression(self):
        env = base_env()
        work = temp_dir(self)
        repo = make_repo(self, parent=work)
        owned = write(repo, "README.md", "Adopter-owned content.\n")
        write(repo, ".claude/hooks/adopter-owned", "Adopter-owned hook.\n")
        inputs = store_inputs(BIN_DIR.parent)
        trees = []
        for harness in ("claude-code", "codex"):
            tree = work / harness
            trees.append(tree)
            emitted = targets()[harness].emit(inputs)
            for name, content in emitted.files.items():
                path = write(tree, name, content)
                if name in emitted.executable:
                    path.chmod(0o755)
        stage = work / "stage"
        stage.mkdir()
        plan = ADOPT.build_plan(repo, trees, [])
        plan["timestamp"] = "20270102T020000Z"
        self.assertEqual(plan["conflicts"], [])
        dump(stage / "plan.json", plan)
        review = dump(work / "review.json", {
            "plan_sha256": ADOPT.digest((stage / "plan.json").read_bytes()),
            "reviewer": "synthetic fixture reviewer", "findings": []})
        approval = dump(work / "approval.json", {
            "plan_sha256": ADOPT.digest((stage / "plan.json").read_bytes()),
            "review_sha256": ADOPT.digest(review.read_bytes()),
            "human": "synthetic fixture human", "go": True,
            "gate": "synthetic local fixture", "rulings": {}})
        ADOPT.apply(stage, review, approval)
        commit(repo, "adopted fixture", env=env)
        before = tree_bytes(repo)
        # Deliberately do not inherit helpers.base_env's masking of #454.
        child_env = base_env(PYTHONDONTWRITEBYTECODE=None, PYTHONPYCACHEPREFIX=None)
        self.assertNotIn("PYTHONDONTWRITEBYTECODE", child_env)
        self.assertEqual(git(repo, "status", "--porcelain", "--untracked-files=all", env=env)[1], "")
        for harness in (".claude", ".codex"):
            for name in ("intake-branch-guard", "decision-log-append-only", "lane-guard",
                         "review-artifact-immutable", "store-lint", "push-readback"):
                extra = ["--lane", "tests"] if name == "lane-guard" else []
                if name == "store-lint":
                    extra = ["--check", "generated-filename"]
                command = [sys.executable, str(repo / harness / "hooks" / name), *extra]
                if harness == ".codex":
                    command = [sys.executable, str(repo / harness / "hooks/codex-hook"),
                               "script", "[]", name, *extra]
                payload = {"tool_name": "Write", "cwd": str(repo),
                           "tool_input": {"file_path": str(repo / "tests/test_allowed.py"
                                                        if name == "lane-guard" else owned),
                                          "content": "safe"}}
                # The denied case also confirms suppression precedes helpers on
                # failing exits; the scripts inspect only and do not write files.
                outcomes = [(payload, 0)]
                if name == "intake-branch-guard":
                    outcomes.append(({**payload, "tool_input": {
                        "file_path": str(repo / "rules/R9999.md"), "content": "safe"}}, 2))
                for data, expected in outcomes:
                    with self.subTest(harness=harness, hook=name, expected=expected):
                        proc = subprocess.run(command, input=json.dumps(data), cwd=repo,
                                              env=child_env, text=True, capture_output=True, timeout=10)
                        self.assertEqual(proc.returncode, expected, proc.stderr)
                        self.assertNotIn("Traceback", proc.stderr)
                        self.assertEqual(list(repo.rglob("__pycache__")), [])
                        self.assertEqual(list(repo.rglob("*.pyc")), [])
                        self.assertEqual(tree_bytes(repo), before)
                        self.assertEqual(git(repo, "status", "--porcelain", "--untracked-files=all", env=env)[1], "")
                    # Reset only failed-fixture cache output, so one failing
                    # entrypoint cannot cause another entrypoint's red result.
                    for cache in repo.rglob("__pycache__"):
                        shutil.rmtree(cache)
