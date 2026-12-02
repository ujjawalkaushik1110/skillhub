import json
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import registry_sync

class RegistrySyncTests(unittest.TestCase):
    def test_safe_rel_path_rejects_traversal_and_absolute_paths(self):
        self.assertIsNone(registry_sync.safe_rel_path("../evil.py"))
        self.assertIsNone(registry_sync.safe_rel_path("C:/Windows/system32"))
        self.assertIsNone(registry_sync.safe_rel_path("/etc/passwd"))
        self.assertIsNone(registry_sync.safe_rel_path(".git/config"))
        self.assertEqual(registry_sync.safe_rel_path("references/guide.md"), Path("references/guide.md"))

    def test_skills_sh_scan_paginates_and_persists_rows(self):
        with tempfile.TemporaryDirectory() as tmp:
            original = registry_sync.REG_DIR
            registry_sync.REG_DIR = Path(tmp)
            calls=[]
            def fake(url):
                calls.append(url)
                if "curated" in url:
                    return ({"data":[{"owner":"demo","skills":[]} ]}, {})
                if "page=0" in url:
                    return ({"data":[{"id":"demo/repo/one","name":"one"}],"pagination":{"hasMore":True}}, {})
                return ({"data":[{"id":"demo/repo/two","name":"two"}],"pagination":{"hasMore":False}}, {})
            try:
                with patch.object(registry_sync, "request_json", side_effect=fake):
                    result=registry_sync.sync_skills_sh(pages=5, per_page=500)
                self.assertEqual(result["rows"],2)
                saved=json.loads((Path(tmp)/"skills-sh.json").read_text())
                self.assertEqual(len(saved["skills"]),2)
                self.assertTrue((Path(tmp)/"skills-sh-curated.json").exists())
            finally:
                registry_sync.REG_DIR=original

if __name__=="__main__": unittest.main()
