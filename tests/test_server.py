import json
import os
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))
from apify_b2b_rag_mcp import server as srv  # noqa: E402


class TestFlagshipMcpServer(unittest.TestCase):
    def test_readme_has_zero_line_number_corruption(self):
        rd = (ROOT / "README.md").read_text(encoding="utf-8")
        self.assertNotIn("Showing lines 1-", rd)
        self.assertNotIn("1: # ", rd)
        self.assertNotIn("ponderable_ponderable_zeitgeist", rd)
        self.assertEqual(len(srv.ACTOR_CATALOG), 9)

    def test_payload_builders_match_live_actor_schemas(self):
        p_seo = srv._build_payload("audit_ai_search_geo_and_seo", {"urls": ["apify.com"]})
        self.assertEqual(p_seo["urls"], ["https://apify.com"])
        self.assertTrue(p_seo["checkLlmsTxt"])
        self.assertTrue(p_seo["checkRobotsAiBots"])

        p_shop = srv._build_payload("monitor_shopify_price_and_stock", {"productUrls": ["tentree.com"], "maxProductsPerStore": 15})
        self.assertEqual(p_shop["storeUrls"], ["https://tentree.com"])
        self.assertEqual(p_shop["maxProductsPerStore"], 15)

        p_gh = srv._build_payload("extract_github_repo_and_dev_leads", {"repositories": ["modelcontextprotocol/servers"]})
        self.assertTrue(p_gh["extractDeveloperLeads"])

    def test_both_apify_token_env_vars_accepted(self):
        with patch.dict(os.environ, {"APIFY_TOKEN": "apify_api_test1", "APIFY_API_TOKEN": ""}, clear=False):
            self.assertEqual(srv._resolve_apify_token(), "apify_api_test1")
        with patch.dict(os.environ, {"APIFY_TOKEN": "", "APIFY_API_TOKEN": "apify_api_test2"}, clear=False):
            self.assertEqual(srv._resolve_apify_token(), "apify_api_test2")

    def test_mcp_initialize_tools_list_and_offline_demo_call(self):
        init = srv.handle_request({"jsonrpc": "2.0", "id": 1, "method": "initialize"})
        self.assertEqual(init["result"]["serverInfo"]["version"], "0.4.0")

        tl = srv.handle_request({"jsonrpc": "2.0", "id": 2, "method": "tools/list"})
        self.assertEqual(len(tl["result"]["tools"]), 10)

        dc = srv.handle_request({
            "jsonrpc": "2.0",
            "id": 3,
            "method": "tools/call",
            "params": {"name": "extract_sec_edgar_filings_and_xbrl_rag", "arguments": {"tickersOrCiks": ["NVDA"], "demo": True}},
        })
        self.assertFalse(dc["result"]["isError"])
        self.assertEqual(json.loads(dc["result"]["content"][0]["text"])[0]["ticker"], "NVDA")

    def test_cli_demo_and_list_commands(self):
        r_demo = subprocess.run([sys.executable, str(ROOT / "src" / "apify_b2b_rag_mcp" / "server.py"), "demo"], capture_output=True, text=True, encoding="utf-8", check=True)
        self.assertIn("Nimbus Insulated Rain Jacket", r_demo.stdout)
        self.assertIn("215.94B", r_demo.stdout)

        r_list = subprocess.run([sys.executable, str(ROOT / "src" / "apify_b2b_rag_mcp" / "server.py"), "list"], capture_output=True, text=True, encoding="utf-8", check=True)
        self.assertIn("https://apify.com/ponderable_zeitgeist/ecommerce-shopify-price-stock-monitor", r_list.stdout)


if __name__ == "__main__":
    unittest.main()
