import os
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import state_guard


class StateGuardTest(unittest.TestCase):
    def test_sync_sets_missing_repo_identity(self):
        with tempfile.TemporaryDirectory() as tmp:
            repo = os.path.join(tmp, "repo")
            home = os.path.join(tmp, "home")
            os.makedirs(repo)
            os.makedirs(home)

            def git(*args):
                return subprocess.run(
                    ["git", *args],
                    cwd=repo,
                    capture_output=True,
                    text=True,
                    check=True,
                )

            git("init", "-q")
            os.makedirs(os.path.join(repo, "state"))
            state_path = os.path.join(repo, "state", "test.json")
            with open(state_path, "w", encoding="utf-8") as handle:
                handle.write("{}\n")
            git("add", "state/test.json")
            git(
                "-c",
                "user.name=Base",
                "-c",
                "user.email=base@example.com",
                "commit",
                "-q",
                "-m",
                "base",
            )
            with open(state_path, "w", encoding="utf-8") as handle:
                handle.write('{"changed":true}\n')

            real_run = subprocess.run

            def run(args):
                if args[:2] == ["git", "push"]:
                    return subprocess.CompletedProcess(args, 0, stdout="", stderr="")
                return real_run(args, capture_output=True, text=True, timeout=120)

            previous_cwd = os.getcwd()
            try:
                os.chdir(repo)
                env = {
                    "HOME": home,
                    "PATH": os.environ.get("PATH", ""),
                    "GIT_CONFIG_NOSYSTEM": "1",
                }
                with (
                    patch.dict(os.environ, env, clear=True),
                    patch.object(state_guard, "_run", side_effect=run),
                ):
                    result = state_guard.sync("main", ("state/",), "test sync")
                identity = git("log", "-1", "--format=%an <%ae>").stdout.strip()
                name = git("config", "--get", "user.name").stdout.strip()
                email = git("config", "--get", "user.email").stdout.strip()
            finally:
                os.chdir(previous_cwd)

            self.assertEqual(result, 0)
            self.assertEqual(identity, "earning-bot <action@github.com>")
            self.assertEqual(name, "earning-bot")
            self.assertEqual(email, "action@github.com")

    def test_existing_identity_is_preserved(self):
        def run(args):
            if args[:3] == ["git", "config", "--get"]:
                return subprocess.CompletedProcess(args, 0, stdout="custom\n", stderr="")
            raise AssertionError(args)

        with patch.object(state_guard, "_run", side_effect=run):
            state_guard._ensure_git_identity()


if __name__ == "__main__":
    unittest.main()
