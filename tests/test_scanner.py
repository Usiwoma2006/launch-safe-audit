import sys
sys.path.insert(0, "scripts")

from scanner import list_files, find_secrets


def scan(folder):
    findings = []
    for path in list_files(folder):
        findings.extend(find_secrets(path))
    return findings


def test_vulnerable_app():
    assert len(scan("tests/vulnerable_apps/app1")) == 3


def test_secure_app():
    assert scan("tests/secure_apps/app1") == []


def test_secrets_are_masked():
    for path, number, secret in scan("tests/vulnerable_apps/app1"):
        assert secret.endswith("****")
        assert "FAKE" not in secret