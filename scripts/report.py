import os

import scanner

ORDER = ["Critical", "High"]


def secret_finding(path, line, masked):
    live = masked.startswith(("sk_live_", "sb_secret_"))
    return {
        "severity": "Critical" if live else "High",
        "title": "A secret key or password is written in this file",
        "file": path,
        "line": line,
        "detail": ("Found a password or key (hidden for safety)" if masked == "****" else f"Found `{masked}`")
                  + ". Anyone who sees this file can use it to get into your accounts or data.",
        "fix": "Create a new key or password with the service that issued it and turn off the old one. "
               "Keep the new one in a `.env` file that git ignores, and have your code read it from there. "
               "Never put it in code that runs in the browser.",
    }


def env_finding(path):
    return {
        "severity": "High",
        "title": "Your `.env` file is not ignored by git",
        "file": path,
        "line": None,
        "detail": "This file usually holds private keys. Git could upload it with your code.",
        "fix": "Add `.env*` on its own line in the `.gitignore` file (add `!.env.example` below it to keep your example). "
               "If the file was already committed, run `git rm --cached` on it, then replace every key inside it.",
    }


def table_finding(path, line, name):
    return {
        "severity": "Critical",
        "title": f"Database table `{name}` has no row-level security",
        "file": path,
        "line": line,
        "detail": "Row-level security controls who can see each row. Without it, strangers may be able to read or change this table.",
        "fix": f"Run `alter table {name} enable row level security;` in Supabase and add it to your SQL file. "
               "Then add policies saying who may read or change rows, or your app will get no data back.",
    }


def collect(folder):
    """Return (findings, unchecked)."""
    findings, unchecked = [], []
    files = scanner.list_files(folder)
    for path in files:
        if scanner.is_real_env(os.path.basename(path)):
            ignored = scanner.check_ignored(path)
            if ignored is True:
                continue  # secrets belong in an ignored .env
            if ignored is False:
                findings.append(env_finding(path))
            else:
                unchecked.append(path)
        findings += [secret_finding(*f) for f in scanner.find_secrets(path)]

    findings += [table_finding(*t) for t in scanner.find_exposed_tables(files)]
    return findings, unchecked


def build_report(folder, findings, unchecked):
    out = ["# Launch-Safe Audit report", ""]
    if findings:
        counts = ", ".join(
            f"{sum(f['severity'] == s for f in findings)} {s}" for s in ORDER
        )
        out += [f"**Fix these before you launch.** Problems found: {counts}.", ""]
    else:
        out += ["**These checks found no problems.**", ""]

    ranked = sorted(findings, key=lambda f: ORDER.index(f["severity"]))
    for number, f in enumerate(ranked, start=1):
        out += [
            f"## {number}. {f['severity']}: {f['title']}",
            "",
            f"- **File:** `{os.path.relpath(f['file'], folder)}`",
            f"- **Line:** {f['line'] or 'whole file'}",
            f"- **What this means:** {f['detail']}",
            f"- **How to fix it:** {f['fix']}",
            "",
        ]

    if unchecked:
        out += ["## Could not check", ""]
        out += [
            f"- Whether git ignores `{os.path.relpath(p, folder)}` (is git installed, and is this a git project?)"
            for p in unchecked
        ]
        out.append("")

    out += [
        "## What was checked",
        "",
        "This report looks for three common launch mistakes: leaked secrets, `.env` files "
        "that could accidentally be committed to Git, and Supabase database tables "
        "without row-level security (RLS) enabled.",
        "",
        "It's a strong first check, not a full security review. Before launching, "
        "also review your login system, payments, live website and third-party packages.",
        "",
    ]
    return "\n".join(out)