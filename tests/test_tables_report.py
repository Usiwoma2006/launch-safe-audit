import os
import subprocess
import sys
import tempfile
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "scripts"))
import report
import scanner


class Base(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)

    def write(self, name, text):
        path = os.path.join(self.tmp.name, name)
        with open(path, "w", encoding="utf-8") as f:
            f.write(text)
        return path


class TableTests(Base):
    def exposed(self, sql):
        return scanner.find_exposed_tables([self.write("a.sql", sql)])

    def test_table_without_rls_is_flagged_with_line(self):
        found = self.exposed("\ncreate table notes (id int);")
        self.assertEqual([f[1:] for f in found], [(2, "public.notes")])

    def test_enabled_rls_is_clean(self):
        sql = 'CREATE TABLE IF NOT EXISTS "public"."notes" (id int);\nalter table notes\n  enable row level security;'
        self.assertEqual(self.exposed(sql), [])

    def test_commented_out_enable_does_not_count(self):
        sql = "create table notes (id int);\n-- alter table notes enable row level security;"
        self.assertEqual(len(self.exposed(sql)), 1)

    def test_other_schema_is_ignored(self):
        self.assertEqual(self.exposed("create table private.logs (id int);"), [])


class ReportTests(Base):
    def git(self):
        subprocess.run(["git", "init", "-q"], cwd=self.tmp.name, check=True)

    def test_ignored_env_is_clean(self):
        self.git()
        self.write(".gitignore", ".env\n")
        self.write(".env", "API_KEY=abcdefgh12345678\n")
        self.assertEqual(report.collect(self.tmp.name), ([], []))

    def test_unignored_env_is_reported_and_masked(self):
        self.git()
        self.write(".env", "API_KEY=abcdefgh12345678\n")
        findings, unchecked = report.collect(self.tmp.name)
        text = report.build_report(self.tmp.name, findings, unchecked)
        self.assertEqual(len(findings), 2)
        self.assertNotIn("abcdefgh12345678", text)


if __name__ == "__main__":
    unittest.main()