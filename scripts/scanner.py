import os
import re

SKIP = {"node_modules", ".git", ".next", "dist"}
STRIPE_KEY = re.compile(r"sk_(?:test|live)_[A-Za-z0-9]{16,}")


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
    prefix = secret[:8]
    return prefix + "****"

def find_secrets(path):
    findings = []
    for number, line in enumerate(read_lines(path), start=1):
        match = STRIPE_KEY.search(line)
        if match:
            findings.append((path, number, mask(match.group())))
    return findings

if __name__ == "__main__":
    for path in list_files("tests"):
        for finding in find_secrets(path):
            print(finding)