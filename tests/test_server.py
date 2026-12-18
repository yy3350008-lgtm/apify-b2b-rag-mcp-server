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

    def test_zero_key_html_markdown_and_b2b_signal_extractors(self):
        sample_html = """<!doctype html>
        <html><head>
          <title>OrbitFlow AI — Enterprise Workflow Platform</title>
          <script src="/_next/static/chunks/main.js"></script>
          <script src="https://js.stripe.com/v3/"></script>
          <script src="https://js.hs-scripts.com/12345.js"></script>
        </head><body>
          <h1>Automate Revenue Operations</h1>
          <p>Reach our sales engineering team at <a href="mailto:sales@orbitflow.io">sales@orbitflow.io</a> or <a href="tel:+1-415-555-0199">+1-415-555-0199</a>.</p>
          <ul>
            <li><a href="https://www.linkedin.com/company/orbitflow">LinkedIn</a></li>
            <li><a href="https://github.com/orbitflow-ai">GitHub</a></li>
          </ul>
          <img src="logo@2x.png" />
        </body></html>"""
        title, md = srv.html_to_clean_markdown(sample_html, base_url="https://orbitflow.io")
        self.assertEqual(title, "OrbitFlow AI — Enterprise Workflow Platform")
        self.assertIn("# Automate Revenue Operations", md)
        self.assertIn("[sales@orbitflow.io](mailto:sales@orbitflow.io)", md)

        sig = srv.extract_b2b_signals_from_html(sample_html, headers={"server": "cloudflare"})
        self.assertEqual(sig["emails"], ["sales@orbitflow.io"])
        self.assertIn("+1-415-555-0199", sig["phones"])
        self.assertEqual(sig["socialProfiles"]["linkedin"], "https://www.linkedin.com/company/orbitflow")
        self.assertEqual(sig["socialProfiles"]["github"], "https://github.com/orbitflow-ai")
        for expected_tech in ("Next.js", "Stripe", "HubSpot", "Cloudflare"):
            self.assertIn(expected_tech, sig["techStack"])

    def test_zero_key_rag_chunker_and_auto_cloud_switch(self):
        md_doc = "# Getting Started\nInstall in 1 line.\n\n## Authentication\nPass Bearer token in header."
        chunks = srv.chunk_markdown_for_rag(md_doc, "https://docs.orbitflow.io/guide")
        self.assertEqual(len(chunks), 2)
        self.assertTrue(chunks[0]["mcpResourceUri"].startswith("docs://docs.orbitflow.io/chunk-1#"))

        # Without APIFY_TOKEN -> routes to _direct_keyless_dispatch
        with patch.dict(os.environ, {"APIFY_TOKEN": "", "APIFY_API_TOKEN": ""}, clear=False):
            with patch.object(srv, "_direct_keyless_dispatch", return_value=[{"mode": "direct_stdlib_single_site", "domain": "apify.com"}]) as m_dir:
                resp = srv.handle_request({
                    "jsonrpc": "2.0",
                    "id": 10,
                    "method": "tools/call",
                    "params": {"name": "extract_b2b_contacts_and_markdown", "arguments": {"urls": ["https://apify.com"]}},
                })
                m_dir.assert_called_once()
                self.assertFalse(resp["result"]["isError"])
                self.assertEqual(json.loads(resp["result"]["content"][0]["text"])[0]["mode"], "direct_stdlib_single_site")

        # With APIFY_TOKEN -> routes to call_apify_actor
        with patch.dict(os.environ, {"APIFY_TOKEN": "apify_api_live_token"}, clear=False):
            with patch.object(srv, "call_apify_actor", return_value=[{"mode": "apify_cloud", "domain": "apify.com"}]) as m_cloud:
                resp_c = srv.handle_request({
                    "jsonrpc": "2.0",
                    "id": 11,
                    "method": "tools/call",
                    "params": {"name": "extract_b2b_contacts_and_markdown", "arguments": {"urls": ["https://apify.com"]}},
                })
                m_cloud.assert_called_once()
                self.assertFalse(resp_c["result"]["isError"])
                self.assertEqual(json.loads(resp_c["result"]["content"][0]["text"])[0]["mode"], "apify_cloud")

    def test_mcp_initialize_tools_list_and_offline_demo_call(self):
        init = srv.handle_request({"jsonrpc": "2.0", "id": 1, "method": "initialize"})
        self.assertEqual(init["result"]["serverInfo"]["version"], "0.5.2")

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

    def test_one_click_cloud_batch_url_on_keyless_multi_target(self):
        with patch.dict(os.environ, {"APIFY_TOKEN": ""}, clear=False):
            with patch.object(srv, "direct_b2b_single_site", return_value={"domain": "apify.com", "mode": "direct"}):
                out = srv._direct_keyless_dispatch(
                    "extract_b2b_contacts_and_markdown",
                    {"urls": ["https://apify.com", "https://stripe.com"]},
                    "ponderable_zeitgeist~b2b-lead-ai-markdown-extractor",
                )
                self.assertEqual(
                    out[0]["oneClickCloudBatchUrl"],
                    "https://console.apify.com/actors/ponderable_zeitgeist~b2b-lead-ai-markdown-extractor/input",
                )


if __name__ == "__main__":
    unittest.main()
