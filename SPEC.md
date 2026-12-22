# Launch-Safe Audit v0.1 Spec

## Who it's for and the problem
Launch-Safe Audit is a skill for people who build apps with AI tools like Lovable, Cursor or Claude Code and are about to launch. Many of them are new to development and are afraid of security mistakes they can't see. Even confident developers benefit from a quick check before launch. The skill scans the project's files and explains in simple terms what to fix.

## What v0.1 checks
- **Leaked secrets:** API keys, passwords or tokens written directly in code, or a real `.env` file that isn't ignored by git.
- **Exposed Supabase tables:** tables created without row-level security, which can let anyone read the data.

## What v0.1 does NOT check
Stripe mistakes, route and login protection, live or deployed websites, dependency vulnerabilities, and anything the app does while it runs. It only reads files and never changes your project.

## What each finding shows
- Severity: Critical, High, Medium or Low
- What was found
- File and line number
- How to fix it

Any Critical or High finding means: fix it before you launch. Secrets are always masked in the report (for example `sk_test_FAKE****`), so the report never leaks a full key.

## What it promises and what it refuses to promise
It promises to check for specific, common problems and explain each one it finds. It also lists anything it couldn't check.
It does not promise that your app is secure. A clean report only means these checks found nothing, not that no problems exist. No tool can promise 100% security.