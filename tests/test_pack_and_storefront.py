#!/usr/bin/env python3
"""Unit tests for the free starter workflows, storefront HTML, and OpSec hygiene."""

from __future__ import annotations

import json
import re
import unittest
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
FREE_DIR = REPO_ROOT / "free-workflows"
DOCS_HTML = REPO_ROOT / "docs" / "index.html"
PAID_PACK_DIR = REPO_ROOT.parent / "gumroad-kits" / "n8n-ai-revenue-12-pack" / "workflows"

REQUIRED_TOP = {"name", "nodes", "connections", "settings", "meta"}
REQUIRED_NODE = {"id", "name", "type", "typeVersion", "position", "parameters"}

OPSEC_PATTERNS = [
    ("ModelArk/BytePlus", re.compile(r"\b(modelark|arkcli|ARK_API_KEY|byteplus|volcengine|seed-2\.0)\b", re.I)),
    ("Local home path", re.compile(r"/home/ubuntu\b")),
    ("Real API secret", re.compile(r"\b(sk-[A-Za-z0-9]{20,}|apify_api_[A-Za-z0-9]{15,}|gho_[A-Za-z0-9]{20,}|nvapi-[A-Za-z0-9]{20,})\b")),
    ("Server IPv4", re.compile(r"\b(144\.22\.\d+\.\d+|146\.181\.\d+\.\d+|100\.(104|126)\.\d+\.\d+)\b")),
    ("Personal Gmail", re.compile(r"[A-Za-z0-9._%+-]+@gmail\.com\b", re.I)),
]


def assert_valid_n8n_workflow(tc: unittest.TestCase, path: Path) -> None:
    raw = path.read_text(encoding="utf-8")
    for label, pat in OPSEC_PATTERNS:
        tc.assertIsNone(pat.search(raw), f"OpSec failure ({label}) in {path.name}")

    data = json.loads(raw)
    tc.assertTrue(REQUIRED_TOP.issubset(data.keys()), f"Missing top keys in {path.name}")
    tc.assertEqual(data["settings"].get("executionOrder"), "v1")
    nodes = data["nodes"]
    tc.assertGreaterEqual(len(nodes), 5)

    names = set()
    ids = set()
    has_sticky = False
    has_retry_or_err = False
    for n in nodes:
        tc.assertTrue(REQUIRED_NODE.issubset(n.keys()), f"Missing node keys in {path.name}")
        tc.assertNotIn(n["id"], ids, f"Duplicate node id in {path.name}")
        tc.assertNotIn(n["name"], names, f"Duplicate node name in {path.name}")
        ids.add(n["id"])
        names.add(n["name"])
        if n["type"] == "n8n-nodes-base.stickyNote":
            has_sticky = True
        if n.get("retryOnFail") is True or n.get("onError") in {"continueErrorOutput", "continueRegularOutput"}:
            has_retry_or_err = True

    tc.assertTrue(has_sticky, f"Missing sticky note in {path.name}")
    tc.assertTrue(has_retry_or_err, f"Missing retry/error handling in {path.name}")

    connected = set()
    for src, ports in data["connections"].items():
        tc.assertIn(src, names, f"Unknown source '{src}' in {path.name}")
        connected.add(src)
        for branches in ports.values():
            for branch in branches:
                for edge in branch:
                    tc.assertIn(edge["node"], names, f"Unknown target '{edge['node']}' in {path.name}")
                    connected.add(edge["node"])

    for n in nodes:
        if n["type"] != "n8n-nodes-base.stickyNote":
            tc.assertIn(n["name"], connected, f"Orphan node '{n['name']}' in {path.name}")


class TestWorkflowsAndStorefront(unittest.TestCase):
    def test_two_free_starter_workflows_valid(self) -> None:
        expected = {
            "01_webhook_dlq_idempotency_shield.json",
            "06_rss_to_ai_rag_newsletter_engine.json",
        }
        actual = {p.name for p in FREE_DIR.glob("*.json")}
        self.assertEqual(actual, expected)
        for name in sorted(expected):
            assert_valid_n8n_workflow(self, FREE_DIR / name)

    def test_paid_pack_all_12_valid_and_synced_when_present(self) -> None:
        if not PAID_PACK_DIR.exists():
            self.skipTest("Paid pack directory not co-located in CI clone")
        paid_files = sorted(PAID_PACK_DIR.glob("*.json"))
        self.assertEqual(len(paid_files), 12)
        for wf in paid_files:
            assert_valid_n8n_workflow(self, wf)
        for free_wf in FREE_DIR.glob("*.json"):
            self.assertEqual(
                free_wf.read_text(encoding="utf-8"),
                (PAID_PACK_DIR / free_wf.name).read_text(encoding="utf-8"),
                f"Free starter {free_wf.name} drifted from paid pack",
            )

    def test_storefront_html_csp_and_integrity(self) -> None:
        html = DOCS_HTML.read_text(encoding="utf-8")
        self.assertIn("connect-src 'none'", html)
        self.assertIn("https://pablian.gumroad.com/l/zvzqmv", html)
        self.assertIn("01_webhook_dlq_idempotency_shield.json", html)
        self.assertIn("06_rss_to_ai_rag_newsletter_engine.json", html)
        self.assertIn("12_content_repurposer_devto_linkedin.json", html)
        self.assertNotIn("fetch(", html)
        for label, pat in OPSEC_PATTERNS:
            self.assertIsNone(pat.search(html), f"OpSec failure ({label}) in docs/index.html")

    def test_readme_opsec_clean(self) -> None:
        readme = (REPO_ROOT / "README.md").read_text(encoding="utf-8")
        self.assertIn("https://pablian.gumroad.com/l/zvzqmv", readme)
        self.assertIn("https://pabloian92.github.io/n8n-ai-revenue-workflows/", readme)
        for label, pat in OPSEC_PATTERNS:
            self.assertIsNone(pat.search(readme), f"OpSec failure ({label}) in README.md")


if __name__ == "__main__":
    unittest.main()
