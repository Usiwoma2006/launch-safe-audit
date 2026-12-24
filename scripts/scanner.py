import os
import re

SKIP = {"node_modules", ".git", ".next", "dist"}
PATTERNS = [
    re.compile(r"sk_(?:test|live)_[A-Za-z0-9]{16,}"),
    re.compile(r"sb_secret_[A-Za-z0-9_-]{16,}"),
]

# Only these prefixes are safe to show.
KNOWN_PREFIXES = ("sk_test_", "sk_live_", "sb_secret_")


def list_files(folder):
    file_list = []
    for dirpath, dirnames, filenames in os.walk(folder):
        dirnames[:] = [d for d in dirnames if d not in SKIP]
        for filename in filenames:
            file_list.append(os.path.join(dirpath, filename))
    return sorted(file_list)


def read_lines(path):
    with open(path, encoding="utf-8", errors="ignore") as f:
        return f.readlines()


def mask(secret):
    for prefix in KNOWN_PREFIXES:
        if secret.startswith(prefix):
            return prefix + "****"
    return "****"


def find_secrets(path):
    findings = []
    for number, line in enumerate(read_lines(path), start=1):
        for pattern in PATTERNS:
            match = pattern.search(line)
            if match:
                findings.append((path, number, mask(match.group())))
    return findings


if __name__ == "__main__":
    for path in list_files("tests"):
        for finding in find_secrets(path):
            print(finding)