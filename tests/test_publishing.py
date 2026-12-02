import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


class PublishingPackageTests(unittest.TestCase):
    def test_github_publisher_targets_requested_repository(self):
        script = (ROOT / "scripts" / "publish_to_github.ps1").read_text(encoding="utf-8")
        metadata = json.loads((ROOT / "REPOSITORY_METADATA.json").read_text(encoding="utf-8"))
        self.assertEqual(metadata["repository"], "ujjawalkaushik1110/skillhub")
        self.assertIn("$Owner = 'ujjawalkaushik1110'", script)
        self.assertIn("$Repository = 'skillhub'", script)
        self.assertIn("$RepoUrl = \"https://github.com/$RepoSlug.git\"", script)
        self.assertIn("--description", script)
        self.assertIn("--add-topic", script)

    def test_batch_entrypoint_and_powershell_engine_exist(self):
        self.assertTrue((ROOT / "PUBLISH_TO_GITHUB.bat").is_file())
        self.assertTrue((ROOT / "scripts" / "publish_to_github.ps1").is_file())
        batch = (ROOT / "PUBLISH_TO_GITHUB.bat").read_text(encoding="utf-8")
        self.assertIn("publish_to_github.ps1", batch)

    def test_publisher_handles_native_stderr_under_windows_powershell_stop_mode(self):
        script = (ROOT / "scripts" / "publish_to_github.ps1").read_text(encoding="utf-8")
        self.assertIn("$previousErrorActionPreference = $ErrorActionPreference", script)
        self.assertIn("$ErrorActionPreference = 'Continue'", script)
        self.assertIn("$nativeCode = $LASTEXITCODE", script)
        self.assertIn("ForEach-Object { Write-Host ($_.ToString()) }", script)
        self.assertIn("Windows PowerShell 5.1 turns native stderr lines", script)

    def test_git_output_probe_tolerates_expected_native_stderr_in_powershell_51(self):
        script = (ROOT / "scripts" / "publish_to_github.ps1").read_text(encoding="utf-8")
        start = script.index("function Get-GitOutput")
        end = script.index("function Ensure-Authentication", start)
        helper = script[start:end]
        self.assertIn("$previousErrorActionPreference = $ErrorActionPreference", helper)
        self.assertIn("$ErrorActionPreference = 'Continue'", helper)
        self.assertIn("$output = & $script:GitExe @Arguments 2>$null", helper)
        self.assertIn("$code = $LASTEXITCODE", helper)
        self.assertIn("$ErrorActionPreference = $previousErrorActionPreference", helper)

    def test_first_run_adds_origin_only_after_checking_remote_names(self):
        script = (ROOT / "scripts" / "publish_to_github.ps1").read_text(encoding="utf-8")
        start = script.index("function Ensure-GitRepository")
        end = script.index("function Test-StagedFilesForSecrets", start)
        helper = script[start:end]
        self.assertIn("remoteNames = Get-GitOutput", helper)
        self.assertIn("if (-not $hasOrigin)", helper)
        self.assertIn("remote', 'add', 'origin', $RepoUrl", helper)
        self.assertIn("remote', 'get-url', 'origin'", helper)

    def test_publisher_validates_python_310_for_selected_interpreter(self):
        script = (ROOT / "scripts" / "publish_to_github.ps1").read_text(encoding="utf-8")
        self.assertIn("sys.version_info >= (3,10)", script)
        self.assertIn("checking python on PATH", script)
        self.assertIn("Python 3.10+ was not found", script)

    def test_publisher_avoids_force_push_and_runs_validation_before_push(self):
        script = (ROOT / "scripts" / "publish_to_github.ps1").read_text(encoding="utf-8")
        self.assertIn("Run-ProjectValidation", script)
        self.assertIn("Test-StagedFilesForSecrets", script)
        self.assertIn("push', '--set-upstream'", script)
        self.assertNotIn("push', '--force", script)
        self.assertIn("--allow-unrelated-histories", script)

    def test_publisher_verifies_remote_head_after_push(self):
        script = (ROOT / "scripts" / "publish_to_github.ps1").read_text(encoding="utf-8")
        self.assertIn("Verifying the published remote commit", script)
        self.assertIn("Remote branch verification mismatch", script)
        self.assertIn("ls-remote --heads origin", script)

    def test_self_updater_defaults_to_published_skillshub_repository(self):
        cli = (ROOT / "scripts" / "skillshub.py").read_text(encoding="utf-8")
        updater = (ROOT / "scripts" / "autonomy.py").read_text(encoding="utf-8")
        self.assertIn('default="ujjawalkaushik1110/skillhub"', cli)
        self.assertIn('or "ujjawalkaushik1110/skillhub"', updater)
        self.assertIn('Path("scripts/publish_to_github.ps1")', updater)

    def test_gitignore_excludes_local_downloads_and_private_skills(self):
        ignore = (ROOT / ".gitignore").read_text(encoding="utf-8")
        self.assertIn("sources/*", ignore)
        self.assertIn("incoming/*", ignore)
        self.assertIn("feedback.json", ignore)
        self.assertIn("skills/*", ignore)
        self.assertIn("*.pem", ignore)


if __name__ == "__main__":
    unittest.main()
