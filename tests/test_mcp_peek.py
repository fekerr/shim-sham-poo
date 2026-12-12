"""Unit tests for shim_sham_poo.mcp_peek."""

import unittest

from shim_sham_poo.mcp_peek import summarize_mesh_status


class TestMcpPeek(unittest.TestCase):
    """Verify MCP traffic peek formatting."""

    def test_summarize_mesh_status(self) -> None:
        sample = {
            "nodes": {
                "core12": {"online": True, "latency": "0.2 ms"},
                "hsw": {"online": False, "latency": "unknown"},
            }
        }
        out = summarize_mesh_status(sample)
        self.assertIn("core12(0.2 ms)", out)
        self.assertIn("offline=[hsw]", out)


if __name__ == "__main__":
    unittest.main()
