import os
import subprocess
import tempfile
import unittest

import sys

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))

from scanner import check_ignored, is_real_env


class TestCheckIgnored(unittest.TestCase):

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.folder = temp.name
        self.env_path = self.write(".env", "SECRET=test123\n")

    def write(self, name, text):
        path = os.path.join(self.folder, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return path

    def git(self, *args):
        subprocess.run(["git", *args], cwd=self.folder,
                       capture_output=True, check=True)

    def make_repo(self):
        self.git("init")
        # Stop your global ignore file affecting the result.
        self.git("config", "core.excludesFile", os.devnull)

    def test_not_ignored(self):
        self.make_repo()
        self.assertIs(check_ignored(self.env_path), False)

    def test_ignored(self):
        self.make_repo()
        self.write(".gitignore", ".env\n")
        self.assertIs(check_ignored(self.env_path), True)

    def test_no_git_repo(self):
        self.assertIsNone(check_ignored(self.env_path))


class TestIsRealEnv(unittest.TestCase):

    def test_names(self):
        self.assertTrue(is_real_env(".env"))
        self.assertTrue(is_real_env(".env.local"))
        self.assertFalse(is_real_env(".env.example"))
        self.assertFalse(is_real_env(".envrc"))


if __name__ == "__main__":
    unittest.main()