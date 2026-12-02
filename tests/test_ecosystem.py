import json
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import ecosystem


class EcosystemTests(unittest.TestCase):
    def test_catalog_contains_requested_major_agents_and_app_types(self):
        apps = json.loads((ecosystem.ROOT / "app_catalog.json").read_text(encoding="utf-8"))
        names = {a["name"].casefold() for c in apps["categories"] for a in c["apps"]}
        for expected in ["claude code", "claude desktop / claude app", "qwen code", "openai codex cli", "gemini cli", "opencode", "cursor", "windsurf", "ollama", "n8n"]:
            self.assertIn(expected, names)
        self.assertTrue(any(c["id"] == "local_model_runtimes" for c in apps["categories"]))

    def test_skill_cli_agents_has_core_targets(self):
        agents = json.loads((ecosystem.ROOT / "agents.json").read_text(encoding="utf-8"))["agents"]
        for expected in ["claude-code", "codex", "qwen-code", "gemini-cli", "opencode", "cursor", "cline", "roo", "kilo", "github-copilot", "goose", "zed"]:
            self.assertIn(expected, agents)

    def test_generate_configs_writes_canonical_path(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            with patch.object(ecosystem, "INTEGRATIONS_DIR", root / "integrations"), patch.object(ecosystem, "SKILLS_DIR", root / "skills"):
                self.assertEqual(ecosystem.generate_configs(), 0)
            qwen = json.loads((root / "integrations/qwen-settings-snippet.json").read_text())
            opencode = json.loads((root / "integrations/opencode.jsonc-snippet.json").read_text())
            self.assertEqual(qwen["skills"]["directories"], [str((root / "skills").resolve()).replace("\\", "/")])
            self.assertEqual(opencode["skills"], [str((root / "skills").resolve()).replace("\\", "/")])

    def test_claude_export_creates_one_skill_zip(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            skill = root / "skills" / "example-skill"
            skill.mkdir(parents=True)
            (skill / "SKILL.md").write_text("---\nname: example-skill\ndescription: An example skill\n---\n# Example\n", encoding="utf-8")
            (skill / ".skillshub-managed.json").write_text("{}", encoding="utf-8")
            (skill / "PROVENANCE.md").write_text("internal", encoding="utf-8")
            with patch.object(ecosystem, "SKILLS_DIR", root / "skills"), patch.object(ecosystem, "EXPORT_DIR", root / "exports"):
                self.assertEqual(ecosystem.export_claude_desktop(), 0)
            import zipfile
            archive = root / "exports" / "example-skill.zip"
            self.assertTrue(archive.is_file())
            with zipfile.ZipFile(archive) as zf:
                names = zf.namelist()
                self.assertIn("example-skill/SKILL.md", names)
                self.assertNotIn("example-skill/PROVENANCE.md", names)
                self.assertNotIn("example-skill/.skillshub-managed.json", names)


if __name__ == "__main__":
    unittest.main()
