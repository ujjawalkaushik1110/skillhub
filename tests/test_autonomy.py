import json
import tempfile
import unittest
from argparse import Namespace
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from unittest.mock import patch

import sys
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "scripts"))
import autonomy


class AutonomyTests(unittest.TestCase):
    def test_github_repo_from_registry(self):
        self.assertEqual(
            autonomy._github_repo({"source": "foo/bar", "installUrl": "https://github.com/foo/bar"}),
            "foo/bar",
        )
        self.assertIsNone(autonomy._github_repo({"source": "mintlify.com", "installUrl": "https://mintlify.com"}))

    def test_feedback_personalizes_recommendation_without_network(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            catalog = root / "catalog.json"
            feedback = root / "feedback.json"
            catalog.write_text(json.dumps({"skills": [
                {"name": "react-ui", "description": "Build React components and UI tests", "source_url": "https://example.test", "hub_path": "skills/react-ui"},
                {"name": "python-data", "description": "Analyze CSV datasets with Python", "source_url": "https://example.test", "hub_path": "skills/python-data"},
            ]}), encoding="utf-8")
            feedback.write_text(json.dumps({"ratings": [{"skill": "react-ui", "rating": 5}, {"skill": "react-ui", "rating": 5}]}), encoding="utf-8")
            with patch.object(autonomy, "CATALOG_FILE", catalog), patch.object(autonomy, "FEEDBACK_FILE", feedback):
                out = StringIO()
                with redirect_stdout(out):
                    code = autonomy.recommend("React component", 2)
                self.assertEqual(code, 0)
                self.assertLess(out.getvalue().find("react-ui"), out.getvalue().find("python-data"))

    def test_discover_adds_registry_source_and_respects_caps(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sources_path = root / "sources.json"
            report_path = root / "discovery-report.json"
            sources_path.write_text(json.dumps({"repositories": [], "discovery_catalogs": []}), encoding="utf-8")
            original_sources_file = autonomy.SOURCES_FILE
            original_report_file = autonomy.DISCOVERY_FILE
            original_log_dir = autonomy.LOG_DIR
            autonomy.SOURCES_FILE = sources_path
            autonomy.DISCOVERY_FILE = report_path
            autonomy.LOG_DIR = root
            def fake_get_json(url):
                if "skills.sh/api/v1/skills" in url:
                    return {"data": [{"source": "example-org/skills", "installUrl": "https://github.com/example-org/skills", "slug": "demo"}], "pagination": {"hasMore": False}}
                return {"items": [], "total_count": 0}
            args = Namespace(pages=1, github_pages=1, gitlab_pages=1, max_repos=1, max_total_sources=1, skip_github=True, skip_gitlab=True, exhaustive=False)
            try:
                with patch.object(autonomy, "_get_json", side_effect=fake_get_json):
                    out = StringIO()
                    with redirect_stdout(out):
                        code = autonomy.discover(args)
                self.assertEqual(code, 0)
                sources = json.loads(sources_path.read_text(encoding="utf-8"))
                self.assertEqual(len(sources["repositories"]), 1)
                self.assertEqual(sources["repositories"][0]["git_url"], "https://github.com/example-org/skills.git")
                self.assertTrue(report_path.is_file())
            finally:
                autonomy.SOURCES_FILE = original_sources_file
                autonomy.DISCOVERY_FILE = original_report_file
                autonomy.LOG_DIR = original_log_dir


    def test_gitlab_discovery_adds_public_project_candidates(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            sources_path = root / "sources.json"
            report_path = root / "discovery-report.json"
            sources_path.write_text(json.dumps({"repositories": [], "discovery_catalogs": []}), encoding="utf-8")
            original_sources_file = autonomy.SOURCES_FILE
            original_report_file = autonomy.DISCOVERY_FILE
            original_log_dir = autonomy.LOG_DIR
            autonomy.SOURCES_FILE = sources_path
            autonomy.DISCOVERY_FILE = report_path
            autonomy.LOG_DIR = root
            def fake_get_json(url):
                if "skills.sh/api/v1/skills" in url:
                    return {"data": [], "pagination": {"hasMore": False}}
                if "gitlab.com/api/v4/projects" in url:
                    if "search=agent+skills" in url:
                        return [{"http_url_to_repo": "https://gitlab.com/example/agent-skills.git", "web_url": "https://gitlab.com/example/agent-skills", "path_with_namespace": "example/agent-skills", "default_branch": "main", "star_count": 12}]
                    return []
                return {"items": [], "total_count": 0}
            args = Namespace(pages=1, github_pages=1, gitlab_pages=1, max_repos=5, max_total_sources=10, skip_github=True, skip_gitlab=False, exhaustive=False)
            try:
                with patch.object(autonomy, "_get_json", side_effect=fake_get_json):
                    out = StringIO()
                    with redirect_stdout(out):
                        code = autonomy.discover(args)
                self.assertEqual(code, 0)
                sources = json.loads(sources_path.read_text(encoding="utf-8"))
                self.assertTrue(any("gitlab.com/example/agent-skills.git" in x["git_url"] for x in sources["repositories"]))
            finally:
                autonomy.SOURCES_FILE = original_sources_file
                autonomy.DISCOVERY_FILE = original_report_file
                autonomy.LOG_DIR = original_log_dir


if __name__ == "__main__":
    unittest.main()
