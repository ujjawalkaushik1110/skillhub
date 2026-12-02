[CmdletBinding()]
param(
    [switch]$SkipTests,
    [switch]$SkipMetadata,
    [switch]$NoAutoInstall
)

Set-StrictMode -Version Latest
$ErrorActionPreference = 'Stop'

$Owner = 'ujjawalkaushik1110'
$Repository = 'skillhub'
$RepoSlug = "$Owner/$Repository"
$RepoUrl = "https://github.com/$RepoSlug.git"
$RepoWebUrl = "https://github.com/$RepoSlug"
$Description = 'A local-first hub to discover, review, organize and share AI Agent Skills across coding agents, terminals, IDEs and AI tools.'
$Topics = @('agent-skills', 'ai-agents', 'ai-coding', 'skills-manager', 'claude-code', 'openai-codex', 'qwen-code', 'gemini-cli', 'opencode', 'mcp')
$ProjectRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$LogDirectory = Join-Path $ProjectRoot 'logs'
$PublishLog = Join-Path $LogDirectory 'github-publish.log'

function Write-Step([string]$Message) { Write-Host "`n[STEP] $Message" -ForegroundColor Cyan }
function Write-Ok([string]$Message) { Write-Host "[OK]   $Message" -ForegroundColor Green }
function Write-Warn([string]$Message) { Write-Host "[WARN] $Message" -ForegroundColor Yellow }
function Write-Fail([string]$Message) { Write-Host "[ERROR] $Message" -ForegroundColor Red }

function Invoke-Checked {
    param(
        [Parameter(Mandatory=$true)][string]$FilePath,
        [Parameter(Mandatory=$true)][string[]]$ArgumentList,
        [string]$FailureMessage = 'Command failed.',
        [switch]$Quiet
    )
    # Windows PowerShell 5.1 turns native stderr lines into PowerShell error records.
    # Python's unittest -v writes its normal progress lines to stderr, so with the
    # script-wide Stop preference a successful test can otherwise abort on its
    # first line (for example: "test_example ... ok"). Keep native stderr visible,
    # but non-terminating, and always use the process exit code as the authority.
    $previousErrorActionPreference = $ErrorActionPreference
    try {
        $ErrorActionPreference = 'Continue'
        if ($Quiet) {
            & $FilePath @ArgumentList *> $null
        } else {
            & $FilePath @ArgumentList 2>&1 | ForEach-Object { Write-Host ($_.ToString()) }
        }
        $nativeCode = $LASTEXITCODE
    }
    finally {
        $ErrorActionPreference = $previousErrorActionPreference
    }

    if ($null -eq $nativeCode) {
        throw "$FailureMessage The process did not return an exit code."
    }
    if ($nativeCode -ne 0) {
        throw "$FailureMessage Exit code: $nativeCode."
    }
}

function Get-Executable([string]$Name) {
    $command = Get-Command $Name -ErrorAction SilentlyContinue | Select-Object -First 1
    if ($null -ne $command) { return $command.Source }
    return $null
}

function Refresh-CommonInstallPaths {
    $candidates = @(
        "$env:ProgramFiles\Git\cmd",
        "$env:ProgramFiles\Git\bin",
        "$env:LOCALAPPDATA\Programs\Git\cmd",
        "$env:ProgramFiles\GitHub CLI",
        "$env:LOCALAPPDATA\Programs\GitHub CLI"
    )
    foreach ($candidate in $candidates) {
        if ((Test-Path $candidate) -and ($env:Path -notlike "*$candidate*")) {
            $env:Path = "$candidate;$env:Path"
        }
    }
}

function Ensure-Tool([string]$Name, [string]$WingetId, [string]$InstallHint) {
    $found = Get-Executable $Name
    if ($found) { return $found }

    Write-Warn "$Name was not found."
    if ($NoAutoInstall) { throw "$Name is required. $InstallHint" }

    $winget = Get-Executable 'winget'
    if (-not $winget) {
        throw "$Name is required, but winget is unavailable. Install it manually: $InstallHint"
    }

    $answer = Read-Host "Install $Name now with winget? (Y/N)"
    if ($answer -notmatch '(?i)^y(es)?$') {
        throw "$Name installation was declined. Install it and run PUBLISH_TO_GITHUB.bat again. $InstallHint"
    }

    Invoke-Checked -FilePath $winget -ArgumentList @('install', '--id', $WingetId, '--exact', '--source', 'winget', '--accept-source-agreements', '--accept-package-agreements') -FailureMessage "Could not install $Name with winget."
    Refresh-CommonInstallPaths
    $found = Get-Executable $Name
    if (-not $found) { throw "$Name was installed but is not visible in this terminal. Close this window, open a new one, and run PUBLISH_TO_GITHUB.bat again." }
    return $found
}

function Invoke-Git([string[]]$Arguments, [string]$FailureMessage = 'Git command failed.') {
    Invoke-Checked -FilePath $script:GitExe -ArgumentList $Arguments -FailureMessage $FailureMessage
}

function Invoke-Gh([string[]]$Arguments, [string]$FailureMessage = 'GitHub CLI command failed.') {
    Invoke-Checked -FilePath $script:GhExe -ArgumentList $Arguments -FailureMessage $FailureMessage
}

function Get-GitOutput([string[]]$Arguments) {
    # Some expected Git probes return a non-zero exit code and write diagnostics
    # to stderr (for example, `git remote get-url origin` before origin exists,
    # or `git config user.name` before a name is configured). Windows PowerShell
    # 5.1 can promote native stderr records to terminating errors while the
    # script-wide preference is Stop. Temporarily use Continue and rely only on
    # LASTEXITCODE, just as Invoke-Checked does for required commands.
    $previousErrorActionPreference = $ErrorActionPreference
    try {
        $ErrorActionPreference = 'Continue'
        $output = & $script:GitExe @Arguments 2>$null
        $code = $LASTEXITCODE
    }
    finally {
        $ErrorActionPreference = $previousErrorActionPreference
    }
    if ($null -eq $code -or $code -ne 0) { return $null }
    return (($output | Out-String).Trim())
}

function Ensure-Authentication {
    Write-Step 'Checking GitHub authentication'
    & $script:GhExe auth status --hostname github.com
    if ($LASTEXITCODE -ne 0) {
        Write-Warn 'GitHub CLI is not authenticated. A browser-based sign-in will open.'
        Invoke-Gh -Arguments @('auth', 'login', '--hostname', 'github.com', '--git-protocol', 'https', '--web') -FailureMessage 'GitHub sign-in failed or was cancelled.'
    }

    $activeUser = (& $script:GhExe api user --jq '.login' 2>$null | Out-String).Trim()
    if ($LASTEXITCODE -ne 0 -or -not $activeUser) {
        throw 'Could not identify the authenticated GitHub account. Run: gh auth login --hostname github.com --git-protocol https --web'
    }

    if ($activeUser -ne $Owner) {
        Write-Warn "Currently authenticated as '$activeUser'; target repository owner is '$Owner'."
        $switch = Read-Host "Switch to the '$Owner' account if it is already saved in GitHub CLI? (Y/N)"
        if ($switch -match '(?i)^y(es)?$') {
            Invoke-Gh -Arguments @('auth', 'switch', '--hostname', 'github.com', '--user', $Owner) -FailureMessage "Could not switch to GitHub account $Owner."
            $activeUser = (& $script:GhExe api user --jq '.login' 2>$null | Out-String).Trim()
        }
    }
    Write-Ok "Authenticated GitHub account: $activeUser"

    # Configure Git to use GitHub CLI's credential integration. No token is written to this script.
    Invoke-Gh -Arguments @('auth', 'setup-git', '--hostname', 'github.com') -FailureMessage 'Could not configure Git to use GitHub CLI authentication.'
}

function Test-ProjectFiles {
    Write-Step 'Checking project structure and required files'
    $required = @(
        'README.md', 'LICENSE.txt', 'VERSION.txt', 'sources.json', 'agents.json',
        'app_catalog.json', 'mcp_catalogs.json', 'scripts/skillshub.py',
        'scripts/autonomy.py', 'START_HERE.bat', 'PUBLISH_TO_GITHUB.bat'
    )
    foreach ($relative in $required) {
        $path = Join-Path $ProjectRoot $relative
        if (-not (Test-Path $path -PathType Leaf)) { throw "Required file is missing: $relative. Re-extract the complete ZIP." }
    }

    foreach ($name in @('README.md', 'BUILD_INFO.md', 'CHANGELOG.md')) {
        $path = Join-Path $ProjectRoot $name
        $content = Get-Content -LiteralPath $path -Raw -ErrorAction Stop
        if ([string]::IsNullOrWhiteSpace($content)) { throw "$name is empty." }
    }
    Write-Ok 'Required files are present.'
}

function Run-ProjectValidation {
    if ($SkipTests) {
        Write-Warn 'Python tests were skipped by request.'
        return
    }

    Write-Step 'Validating JSON catalogs and Python source'
    $pyLauncher = Get-Executable 'py'
    $python = Get-Executable 'python'
    $pythonExe = $null
    $pythonPrefix = @()

    # Prefer the Python launcher, but do not assume its selected Python is new enough.
    if ($pyLauncher) {
        & $pyLauncher -3 -c 'import sys; raise SystemExit(0 if sys.version_info >= (3,10) else 1)' *> $null
        if ($LASTEXITCODE -eq 0) {
            $pythonExe = $pyLauncher
            $pythonPrefix = @('-3')
        } else {
            Write-Warn 'The Python selected by py -3 is older than 3.10; checking python on PATH.'
        }
    }

    if (-not $pythonExe -and $python) {
        & $python -c 'import sys; raise SystemExit(0 if sys.version_info >= (3,10) else 1)' *> $null
        if ($LASTEXITCODE -eq 0) {
            $pythonExe = $python
            $pythonPrefix = @()
        }
    }

    if (-not $pythonExe) {
        throw 'Python 3.10+ was not found. Install Python 3.10 or newer and rerun PUBLISH_TO_GITHUB.bat.'
    }

    Invoke-Checked -FilePath $pythonExe -ArgumentList ($pythonPrefix + @('-c', 'import sys; print(sys.version)')) -FailureMessage 'Python 3.10+ could not be started.'
    Invoke-Checked -FilePath $pythonExe -ArgumentList ($pythonPrefix + @('-m', 'compileall', '-q', 'scripts')) -FailureMessage 'Python compilation failed.'
    Invoke-Checked -FilePath $pythonExe -ArgumentList ($pythonPrefix + @('-m', 'unittest', 'discover', '-s', 'tests', '-p', 'test_*.py', '-v')) -FailureMessage 'The SkillsHub test suite failed.'
    $jsonFiles = Get-ChildItem -LiteralPath $ProjectRoot -Filter '*.json' -File
    foreach ($file in $jsonFiles) {
        Invoke-Checked -FilePath $pythonExe -ArgumentList ($pythonPrefix + @('-m', 'json.tool', $file.FullName)) -FailureMessage "Invalid JSON: $($file.Name)" -Quiet
    }
    Write-Ok 'Python compilation, unit tests and root JSON catalogs passed.'
}

function Ensure-RepositoryMetadata {
    Write-Step 'Checking the target GitHub repository'
    $json = & $script:GhExe repo view $RepoSlug --json nameWithOwner,defaultBranchRef 2>$null
    if ($LASTEXITCODE -ne 0) {
        throw "Cannot access $RepoWebUrl. Check that the repository exists and the signed-in account has access. Do not create a different repository by mistake."
    }
    $info = ($json | Out-String) | ConvertFrom-Json
    if ($info.nameWithOwner -ne $RepoSlug) { throw "GitHub returned an unexpected repository: $($info.nameWithOwner). Expected $RepoSlug." }
    $branch = $null
    if ($null -ne $info.defaultBranchRef -and $info.defaultBranchRef.name) { $branch = [string]$info.defaultBranchRef.name }
    if ([string]::IsNullOrWhiteSpace($branch)) { $branch = 'main' }
    Write-Ok "Repository verified: $RepoWebUrl (target branch: $branch)"
    return $branch
}

function Set-RepositoryMetadata([string]$Branch) {
    if ($SkipMetadata) { Write-Warn 'Repository description/topics update skipped by request.'; return }

    Write-Step 'Setting GitHub repository description, homepage and topics'
    Invoke-Gh -Arguments @('repo', 'edit', $RepoSlug, '--description', $Description, '--homepage', $RepoWebUrl) -FailureMessage 'Could not update repository description or homepage. Verify repository admin permission.'
    foreach ($topic in $Topics) {
        Invoke-Gh -Arguments @('repo', 'edit', $RepoSlug, '--add-topic', $topic) -FailureMessage "Could not add repository topic '$topic'."
    }
    Write-Ok 'Repository description, homepage and topics updated.'
}

function Ensure-GitRepository([string]$Branch) {
    Write-Step 'Preparing the local Git repository'
    $gitDirectory = Join-Path $ProjectRoot '.git'
    if (-not (Test-Path $gitDirectory -PathType Container)) {
        Invoke-Git -Arguments @('init') -FailureMessage 'Could not initialize Git in the SkillsHub folder.'
    }

    # Check the configured remote names first. Asking Git for a missing remote's
    # URL is a normal first-run condition, but older PowerShell versions may
    # turn Git's stderr diagnostic into a terminating error.
    $remoteNames = Get-GitOutput @('-C', $ProjectRoot, 'remote')
    $hasOrigin = @($remoteNames -split "`r?`n" | Where-Object { $_ -eq 'origin' }).Count -gt 0
    if (-not $hasOrigin) {
        Invoke-Git -Arguments @('-C', $ProjectRoot, 'remote', 'add', 'origin', $RepoUrl) -FailureMessage 'Could not add the GitHub remote.'
        Write-Ok "Added origin remote: $RepoUrl"
    } else {
        $remote = Get-GitOutput @('-C', $ProjectRoot, 'remote', 'get-url', 'origin')
        if ([string]::IsNullOrWhiteSpace($remote)) {
            throw "The origin remote exists but Git could not read its URL. Run: git -C `"$ProjectRoot`" remote -v and repair it before retrying."
        }
        $normalizedRemote = $remote.TrimEnd('/')
        $normalizedTarget = $RepoUrl.TrimEnd('/')
        if ($normalizedRemote -ne $normalizedTarget -and $normalizedRemote -ne $RepoWebUrl) {
            Write-Warn "Existing origin remote is '$remote'."
            $answer = Read-Host "Change origin to '$RepoUrl'? Type YES to confirm"
            if ($answer -cne 'YES') { throw 'The existing remote was not changed. Nothing was pushed.' }
            Invoke-Git -Arguments @('-C', $ProjectRoot, 'remote', 'set-url', 'origin', $RepoUrl) -FailureMessage 'Could not update the origin remote.'
        } else {
            Write-Ok "Origin remote is already configured: $remote"
        }
    }

    $currentBranch = Get-GitOutput @('-C', $ProjectRoot, 'branch', '--show-current')
    if ([string]::IsNullOrWhiteSpace($currentBranch)) {
        Invoke-Git -Arguments @('-C', $ProjectRoot, 'checkout', '-B', $Branch) -FailureMessage "Could not create branch '$Branch'."
    } elseif ($currentBranch -ne $Branch) {
        $branchExists = Get-GitOutput @('-C', $ProjectRoot, 'branch', '--list', $Branch)
        if ($branchExists) {
            Invoke-Git -Arguments @('-C', $ProjectRoot, 'checkout', $Branch) -FailureMessage "Could not switch to '$Branch'."
        } else {
            Invoke-Git -Arguments @('-C', $ProjectRoot, 'branch', '-m', $Branch) -FailureMessage "Could not rename branch to '$Branch'."
        }
    }

    $userName = Get-GitOutput @('-C', $ProjectRoot, 'config', 'user.name')
    if (-not $userName) {
        $userName = Read-Host 'Enter the Git commit author name'
        if ([string]::IsNullOrWhiteSpace($userName)) { throw 'Git author name cannot be empty.' }
        Invoke-Git -Arguments @('-C', $ProjectRoot, 'config', 'user.name', $userName) -FailureMessage 'Could not set Git author name.'
    }
    $userEmail = Get-GitOutput @('-C', $ProjectRoot, 'config', 'user.email')
    if (-not $userEmail) {
        $userEmail = Read-Host 'Enter the Git commit email (use your GitHub noreply email if you prefer privacy)'
        if ([string]::IsNullOrWhiteSpace($userEmail)) { throw 'Git commit email cannot be empty.' }
        Invoke-Git -Arguments @('-C', $ProjectRoot, 'config', 'user.email', $userEmail) -FailureMessage 'Could not set Git author email.'
    }
    Write-Ok "Git repository ready on '$Branch'."
}

function Test-StagedFilesForSecrets {
    Write-Step 'Checking staged files for credentials and private data'
    $files = & $script:GitExe -C $ProjectRoot diff --cached --name-only
    if ($LASTEXITCODE -ne 0) { throw 'Could not inspect staged file names.' }

    $blockedNamePattern = '(?i)(^|/)(\.env(\.(?!example$)[^/]*)?|id_rsa|id_ed25519|credentials?\.json|secrets?\.(json|ya?ml)|token\.txt|.*\.(pem|p12|pfx|key))$'
    $blocked = @($files | Where-Object { $_ -match $blockedNamePattern })
    if ($blocked.Count -gt 0) {
        throw "Potential secret/private files were staged: $($blocked -join ', '). Remove them and add suitable .gitignore rules before publishing."
    }

    $runtimePathPattern = '(?i)^(sources/(?!\.gitkeep$)|incoming/(?!\.gitkeep$|skills-sh/\.gitkeep$)|registries/(?!\.gitkeep$)|logs/(?!\.gitkeep$)|exports/|integrations/|backups/|skills/(?!README\.txt$|skillshub-contributor-guide/))'
    $runtimeFiles = @($files | Where-Object { $_ -match $runtimePathPattern })
    if ($runtimeFiles.Count -gt 0) {
        throw "Local/downloaded runtime content is staged: $($runtimeFiles -join ', '). This publisher excludes it by default to protect private data and third-party licensing. Curate content explicitly before changing .gitignore."
    }

    $tooLarge = @()
    foreach ($relativePath in $files) {
        $localPath = Join-Path $ProjectRoot ($relativePath -replace '/', [IO.Path]::DirectorySeparatorChar)
        if (Test-Path -LiteralPath $localPath -PathType Leaf) {
            $item = Get-Item -LiteralPath $localPath
            if ($item.Length -gt 95MB) { $tooLarge += "$relativePath ($([math]::Round($item.Length / 1MB, 1)) MB)" }
        }
    }
    if ($tooLarge.Count -gt 0) {
        throw "Files larger than 95 MB were staged: $($tooLarge -join ', '). GitHub rejects individual files above 100 MiB on normal Git pushes. Remove them or configure Git LFS deliberately."
    }

    $diff = & $script:GitExe -C $ProjectRoot diff --cached --unified=0
    if ($LASTEXITCODE -ne 0) { throw 'Could not inspect the staged diff.' }
    $diffText = $diff -join "`n"
    $patterns = @(
        'gh[pousr]_[A-Za-z0-9_]{30,}',
        'github_pat_[A-Za-z0-9_]{30,}',
        'AKIA[0-9A-Z]{16}',
        '-----BEGIN (RSA |EC |OPENSSH )?PRIVATE KEY-----'
    )
    foreach ($pattern in $patterns) {
        if ([regex]::IsMatch($diffText, $pattern)) {
            throw 'A possible GitHub token, AWS key or private key was found in the staged diff. Publishing was stopped. Remove the credential, rotate it if it was real, and try again.'
        }
    }
    Write-Ok 'No blocked secret filenames or common token/private-key patterns were detected. This scanner is heuristic, not a guarantee.'
}

function Publish-Commit([string]$Branch) {
    Write-Step 'Staging project files (local runtime data is ignored)'
    Invoke-Git -Arguments @('-C', $ProjectRoot, 'add', '--all') -FailureMessage 'Git could not stage project files.'
    Test-StagedFilesForSecrets

    $staged = & $script:GitExe -C $ProjectRoot diff --cached --name-only
    if ($LASTEXITCODE -ne 0) { throw 'Could not list staged files.' }
    if (@($staged).Count -eq 0) {
        Write-Ok 'No new staged changes. The latest local commit will be pushed if necessary.'
    } else {
        $version = (Get-Content -LiteralPath (Join-Path $ProjectRoot 'VERSION.txt') -Raw).Trim()
        Invoke-Git -Arguments @('-C', $ProjectRoot, 'commit', '-m', "Publish SkillsHub v$version") -FailureMessage 'Git commit failed. Check the author name/email and staged files.'
    }

    Write-Step 'Checking and preserving existing remote history'
    $refs = & $script:GitExe -C $ProjectRoot ls-remote --heads origin "refs/heads/$Branch"
    if ($LASTEXITCODE -ne 0) { throw 'Could not read the remote branch. Check your network, GitHub access and repository URL.' }
    if ($refs) {
        Invoke-Git -Arguments @('-C', $ProjectRoot, 'fetch', 'origin', $Branch) -FailureMessage 'Could not fetch the existing remote branch.'
        & $script:GitExe -C $ProjectRoot merge-base HEAD "origin/$Branch" *> $null
        $mergeBaseCode = $LASTEXITCODE
        if ($mergeBaseCode -eq 0) {
            Invoke-Git -Arguments @('-C', $ProjectRoot, 'merge', '--no-edit', "origin/$Branch") -FailureMessage 'Remote changes could not be merged safely. Resolve the merge conflict manually; do not force-push.'
        } elseif ($mergeBaseCode -eq 1) {
            Write-Warn 'The local and remote repositories have unrelated initial histories. Merging while preferring this package for conflicting files; remote-only files are retained.'
            Invoke-Git -Arguments @('-C', $ProjectRoot, 'merge', '--no-edit', '--allow-unrelated-histories', '-X', 'ours', "origin/$Branch") -FailureMessage 'The remote initial files could not be merged automatically. Resolve conflicts manually; no force-push was used.'
        } else {
            throw 'Could not determine whether local and remote histories share a base.'
        }
    } else {
        Write-Ok "Remote branch '$Branch' is empty or does not exist yet."
    }

    Write-Step "Pushing SkillsHub to $RepoWebUrl"
    Invoke-Git -Arguments @('-C', $ProjectRoot, 'push', '--set-upstream', 'origin', $Branch) -FailureMessage 'Push failed. Check write permissions, branch protection, network and GitHub authentication. Your local commit is preserved.'

    Write-Step 'Verifying the published remote commit'
    $localHead = Get-GitOutput @('-C', $ProjectRoot, 'rev-parse', 'HEAD')
    $remoteRef = & $script:GitExe -C $ProjectRoot ls-remote --heads origin "refs/heads/$Branch"
    if ($LASTEXITCODE -ne 0 -or -not $remoteRef) {
        throw 'Git push returned successfully, but the remote branch could not be verified. Check the repository on GitHub before retrying.'
    }
    $remoteHead = (($remoteRef | Select-Object -First 1) -split '\s+')[0]
    if (-not $localHead -or $remoteHead -ne $localHead) {
        throw "Remote branch verification mismatch. Local HEAD: $localHead; remote HEAD: $remoteHead. Inspect GitHub and local Git status before retrying."
    }
    Write-Ok "Remote branch '$Branch' points to the local commit $localHead."
}

try {
    if (-not (Test-Path (Join-Path $ProjectRoot 'README.md'))) { throw 'Run this script from the extracted SkillsHub project folder.' }
    New-Item -ItemType Directory -Force -Path $LogDirectory | Out-Null
    Start-Transcript -Path $PublishLog -Append | Out-Null
    Set-Location $ProjectRoot

    Write-Host ''
    Write-Host 'SkillsHub GitHub Publisher' -ForegroundColor Cyan
    Write-Host "Project: $ProjectRoot"
    Write-Host "Target : $RepoWebUrl"
    Write-Host ''

    Test-ProjectFiles
    $script:GitExe = Ensure-Tool -Name 'git' -WingetId 'Git.Git' -InstallHint 'https://git-scm.com/download/win'
    $script:GhExe = Ensure-Tool -Name 'gh' -WingetId 'GitHub.cli' -InstallHint 'https://cli.github.com/'
    Run-ProjectValidation
    Ensure-Authentication
    $branch = Ensure-RepositoryMetadata
    Set-RepositoryMetadata -Branch $branch
    Ensure-GitRepository -Branch $branch
    Publish-Commit -Branch $branch

    if (-not $SkipMetadata) {
        Write-Step 'Setting default branch and checking final repository state'
        Invoke-Gh -Arguments @('repo', 'edit', $RepoSlug, '--default-branch', $branch) -FailureMessage 'The files were pushed, but GitHub could not set the default branch automatically. Set it in Settings > Branches.'
    }

    Write-Host ''
    Write-Host 'PUBLISH COMPLETE' -ForegroundColor Green
    Write-Host "Repository: $RepoWebUrl"
    Write-Host "Branch    : $branch"
    Write-Host "README    : $RepoWebUrl/blob/$branch/README.md"
    Write-Host "Log       : $PublishLog"
    Write-Host 'No force-push was used. Local downloaded skill repositories and runtime data are excluded by .gitignore.' -ForegroundColor Green
    Stop-Transcript | Out-Null
    exit 0
}
catch {
    Write-Fail $_.Exception.Message
    Write-Host ''
    Write-Host 'Recovery checklist:' -ForegroundColor Yellow
    Write-Host '  1. Confirm the signed-in GitHub account has write/admin access to ujjawalkaushik1110/skillhub.'
    Write-Host '  2. Run: gh auth status --hostname github.com'
    Write-Host '  3. Run: git -C "<SkillsHub folder>" status'
    Write-Host '  4. Fix the reported issue, then run PUBLISH_TO_GITHUB.bat again.'
    Write-Host '  5. Never use git push --force to bypass a rejected push.'
    try { Stop-Transcript | Out-Null } catch { }
    exit 1
}
