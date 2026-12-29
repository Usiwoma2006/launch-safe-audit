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