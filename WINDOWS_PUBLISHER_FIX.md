# Windows Publisher Fix — v4.1.4

The v4.1.3 publisher passed validation and initialized `.git`, but its first-run Git setup could stop at `error: No such remote 'origin'`. The script probed `git remote get-url origin` before creating the remote. Windows PowerShell 5.1 can promote Git's expected stderr diagnostic to a terminating PowerShell error while `$ErrorActionPreference` is `Stop`.

v4.1.4 fixes this in two ways:

- It lists configured remotes first. If `origin` is absent, it adds the target URL directly; it only queries the origin URL after confirming that the remote exists.
- `Get-GitOutput` temporarily changes the error preference to `Continue` for native Git probes, captures `$LASTEXITCODE`, discards expected stderr, and restores the original preference.

## Continue from a v4.1.3 folder that already has `.git`

Your previous run may have created `.git` but stopped before configuring `origin`. You have two safe options:

1. Extract v4.1.4 into a new folder and run `PUBLISH_TO_GITHUB.bat`; or
2. In the existing project folder, run `git remote add origin https://github.com/ujjawalkaushik1110/skillhub.git`, then rerun `PUBLISH_TO_GITHUB.bat` from that folder.

If Git says the remote already exists, inspect it using `git remote -v`; do not delete or overwrite it blindly. The v4.1.4 publisher handles the missing-origin case automatically.

Do not use `git push --force`. The publisher does not force-push and verifies the remote branch after a successful push.
