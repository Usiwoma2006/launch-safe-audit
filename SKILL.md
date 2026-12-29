# Launch-Safe Audit

Check a project for leaked secrets, an unignored `.env` file and Supabase
tables without row-level security (RLS) before it goes live.

## How to run the scan

1. Identify the project folder to scan. Use the current project unless the
   user names another. If it's unclear, ask.
2. Run the scanner from this skill's folder, pointing it at the project:

   `python <skill-folder>/scripts/scanner.py <project-folder>`

3. Wait for it to finish and read the whole report before replying.
4. Base findings only on the scanner's output. Do not add or guess findings.
5. If the command fails, show the error and say the scan did not complete.
   Never treat a failed scan as a clean project.
6. Do not edit any project files during the scan.

## How to explain the results

1. Start with a one-line summary: how many findings, and of what kind.
2. Never print a secret's value, even partly. Give only the file, the line
   (if reported) and the type of secret.
3. For each finding, write one sentence on what could go wrong if it is
   not fixed, then one fix.
4. For a leaked key, tell the user to revoke it and create a new one.
   Deleting it from the code is not enough if it was ever committed or shared.
5. For an unignored `.env`, add `.env` and `.env.*` to `.gitignore`, keeping
   `!.env.example`. If Git already tracks it, remove it with
   `git rm --cached .env` and replace the keys inside.
6. For a table without RLS, recommend enabling RLS and adding policies.
   Warn that enabling RLS with no policies blocks access through the public API.
7. Ask before changing any file.
8. If there are no findings, reply with this exact text and nothing else:

   "No findings from these three checks: leaked secrets, unignored .env files
   and Supabase tables without row-level security.

   It's a strong first check, not a full security review. Before launching,
   also review your login system, payments, live website and third-party
   packages."

   Do not replace it with your own warning, such as "this does not mean the
   project is secure".