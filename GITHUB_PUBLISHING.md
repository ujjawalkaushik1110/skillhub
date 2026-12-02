# Publish SkillsHub to GitHub

Target repository: <https://github.com/ujjawalkaushik1110/skillhub>

## One-click method

1. Extract the complete `SkillsHub_Autonomous_v4.1.4_GitHub_Publisher.zip` archive.
2. Open the extracted `SkillsHub` directory.
3. Double-click `PUBLISH_TO_GITHUB.bat`.
4. If Git or GitHub CLI is missing, choose **Y** to install it with Windows Package Manager (`winget`), or install manually from the official links below.
5. Complete the browser sign-in requested by GitHub CLI. The authenticated account must have permission to push to the target repository.
6. Enter a Git author name and email if Git has not been configured before. A GitHub noreply email can be used to avoid exposing a personal email in commit metadata.
7. The publisher runs local validation and then publishes the project to the target repository. It checks that the Python interpreter it will actually use is Python 3.10 or newer, even when both the Windows `py` launcher and `python` command are installed.

## What the publisher configures

- Git repository and `origin` remote, using `https://github.com/ujjawalkaushik1110/skillhub.git`.
- The current GitHub default branch, or `main` if the repository is empty.
- GitHub repository description, homepage, topics and default branch using `gh repo edit`.
- Configures this repository as the default trusted upstream for SkillsHub self-update after the first successful push.
- Browser-based `gh auth login` and Git credential setup with `gh auth setup-git`.
- Python compilation, the offline unit test suite and validation of root JSON catalogs.
- A staged-file review for common secret names, common token/private-key patterns, local runtime data and oversized files.
- A normal Git commit and push, followed by `git ls-remote` verification that GitHub points to the same commit as local `HEAD`. It does not use `--force` or delete remote history.

## What is excluded by default

The `.gitignore` and publisher checks intentionally exclude downloaded Git repositories, imported skills beyond the built-in contributor example, incoming snapshots, registry snapshots, feedback, generated catalogs, exports, integration snippets, logs, backups, credential files, local databases and large model weights. These files may be private, generated, very large, or subject to third-party licenses. This is safer for a public repository. Review and curate any additional content before changing these rules.

## Recovery

- Check authentication: `gh auth status --hostname github.com`
- Sign in: `gh auth login --hostname github.com --git-protocol https --web`
- View local Git state: `git status`
- Check remote: `git remote -v`
- Review the log: `logs/github-publish.log`
- If the push is rejected, read the reason (permissions, branch protection, network, rulesets or file size) and fix it. Do not use a force-push to bypass the rejection.
- If a merge conflict occurs, the script stops. Resolve the conflict manually, run tests, then run the publisher again.

## Official prerequisites

- Git for Windows: <https://git-scm.com/download/win>
- GitHub CLI: <https://cli.github.com/>
- GitHub CLI authentication: <https://docs.github.com/en/github-cli/github-cli/authenticating-with-github-cli>
- Git credential storage on Windows: <https://docs.github.com/en/get-started/git-basics/caching-your-github-credentials-in-git?platform=windows>

## Important

The publishing script is a local Windows tool. Its Python tests and static package checks run in the build environment, but it has not performed a live GitHub push from this environment. Browser authentication, Windows PowerShell, permissions and the actual network push must be completed on your PC.
## Troubleshooting: validation stopped on a test line ending in `ok`

Older versions of the publisher could mistake Python's normal verbose test output on stderr for a terminating Windows PowerShell error. The corrected publisher temporarily handles native-command stderr as non-terminating and checks the process exit code instead. This is included in v4.1.3 and later. Download the latest SkillsHub Publisher ZIP and extract it again before retrying.

After `gh auth login` succeeds, you do not need to authenticate again. Run `PUBLISH_TO_GITHUB.bat` from the extracted SkillsHub folder. The publisher initializes Git itself; `git status` will report “not a git repository” until the publisher has passed validation and reached the Git initialization step. Do not run `git push --force`.


## Troubleshooting: `error: No such remote 'origin'` on first publish

This was fixed in v4.1.4. The publisher checks configured remote names before querying `origin` and adds the target remote when missing. If a previous v4.1.3 run already initialized `.git` but stopped before adding the remote, run the v4.1.4 publisher from the existing folder, or add the remote once with:

```powershell
git remote add origin https://github.com/ujjawalkaushik1110/skillhub.git
```

Then rerun `PUBLISH_TO_GITHUB.bat`. If Git reports that `origin` already exists, inspect `git remote -v` instead of replacing it blindly.
