import json
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class V4CatalogTests(unittest.TestCase):
    def load(self, name):
        return json.loads((ROOT / name).read_text(encoding="utf-8"))

    def test_catalogs_are_expanded_and_separate_capability_types(self):
        apps = self.load("app_catalog.json")
        app_count = sum(len(x["apps"]) for x in apps["categories"])
        self.assertGreaterEqual(app_count, 205)
        self.assertGreaterEqual(len(apps["categories"]), 20)
        app_names = {a["name"] for c in apps["categories"] for a in c["apps"]}
        for expected in ["Msty", "LibreChat", "OpenAI API Platform", "CodeRabbit", "Vercel Skills CLI", "Higgsfield", "Runway", "ElevenLabs", "Sora (discontinued)"]:
            self.assertIn(expected, app_names)
        retired = next(a for c in apps["categories"] for a in c["apps"] if a["name"] == "Sora (discontinued)")
        self.assertEqual(retired.get("status"), "discontinued")
        sources = self.load("sources.json")
        self.assertGreaterEqual(len(sources["repositories"]), 50)
        self.assertGreaterEqual(len(sources["discovery_catalogs"]), 55)
        mcp = self.load("mcp_catalogs.json")
        self.assertGreaterEqual(len(mcp["registries"]), 45)
        self.assertTrue(any("mcp" in x["type"] for x in mcp["registries"]))
        self.assertTrue(any("marketplace" in x["type"] for x in mcp["registries"]))
        registry = self.load("registry_catalog.json")
        flattened = [item for key in ("skill_registries", "mcp_registries", "plugin_and_extension_directories", "automation_and_tool_directories") for item in registry[key]]
        self.assertGreaterEqual(len(flattened), 55)
        for expected in ["https://agentpluginsdirectory.com/marketplace", "https://hol.org/plugins", "https://kitscout.dev/", "https://registry.metahub.ai/"]:
            self.assertTrue(any(x.get("url") == expected for x in flattened), expected)
        self.assertTrue(any(x.get("id") == "openai-codex-plugins" and x.get("enabled") is False for x in sources["repositories"]))

    def test_verified_platform_integration_records_exist(self):
        matrix = self.load("integration_matrix.json")
        names = {x["agent"] for x in matrix["integrations"]}
        for expected in ["JetBrains Junie / Junie CLI", "Kiro IDE / Kiro CLI / Kiro Web",
                         "Hugging Face Skills / hf CLI", "Claude Desktop / Claude App / Cowork", "OpenAI Responses API / Agents API"]:
            self.assertIn(expected, names)
        chatgpt = next(x for x in matrix["integrations"] if x["agent"] == "ChatGPT Desktop / ChatGPT Work")
        self.assertIn("eligible Business", chatgpt["evidence"])

    def test_deprecated_openai_skills_repo_not_configured(self):
        sources = self.load("sources.json")
        urls = [x["git_url"].lower() for x in sources["repositories"]]
        self.assertFalse(any("github.com/openai/skills" in x for x in urls))

if __name__ == "__main__":
    unittest.main()
