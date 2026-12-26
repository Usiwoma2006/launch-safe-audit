import os
import re
import subprocess

SKIP = {"node_modules", ".git", ".next", "dist"}
PATTERNS = [
    re.compile(r"sk_(?:test|live)_[A-Za-z0-9]{16,}"),
    re.compile(r"sb_secret_[A-Za-z0-9_-]{16,}"),
]
NAME = r"[\w-]*(?:password|passwd|secret|token|api_?key)[\w-]*"
CODE_ASSIGN = re.compile(NAME + r"""["']?\s*[:=]\s*["']([^"'\s]{8,})["']""", re.I)
ENV_ASSIGN = re.compile(r"^\s*(?:export\s+)?" + NAME + r"""\s*=\s*["']?([^"'\s#]{8,})""", re.I)
SAFE_STARTS = ("pk_", "sb_publishable_", "http://", "https://", "your", "<", "${")

# Only these prefixes are safe to show.
KNOWN_PREFIXES = ("sk_test_", "sk_live_", "sb_secret_")

EXAMPLE_ENDINGS = (".example", ".sample", ".template")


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
    assign = ENV_ASSIGN if is_real_env(os.path.basename(path)) else CODE_ASSIGN
    for number, line in enumerate(read_lines(path), start=1):
        known = [m.group() for p in PATTERNS for m in p.finditer(line)]
        for secret in known:
            findings.append((path, number, mask(secret)))

        if not known:
            for match in assign.finditer(line):
                if not match.group(1).lower().startswith(SAFE_STARTS):
                    findings.append((path, number, "****"))
    return findings


def is_real_env(filename):
    if filename.endswith(EXAMPLE_ENDINGS):
        return False
    return filename == ".env" or filename.startswith(".env.")


def check_ignored(path):
    """Return True (ignored), False (not ignored) or None (couldn't check)."""
    folder = os.path.dirname(path) or "."
    name = os.path.basename(path)
    try:
        result = subprocess.run(
            ["git", "check-ignore", "-q", "--", name],
            cwd=folder,
            capture_output=True,
        )
    except FileNotFoundError:
        return None  # git isn't installed

    if result.returncode == 0:
        return True
    if result.returncode == 1:
        return False
    return None  # e.g. not a git repo


if __name__ == "__main__":
    for path in list_files("tests"):
        for finding in find_secrets(path):
            print(finding)

        if is_real_env(os.path.basename(path)):
            ignored = check_ignored(path)
            if ignored is False:
                print(("High", path, ".env file is not ignored by git"))
            elif ignored is None:
                print(("Couldn't check", path, "is it ignored by git?"))