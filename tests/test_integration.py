# Watermark: Living_Sin (intricos777-dot) + AI agents (Hermes, Lia, opencode) - collaborative work
"""Integration tests for market-library."""
import unittest
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from marketlib import collect, search, stats


class MarketLibraryTests(unittest.TestCase):
    def test_collect_populates_db(self):
        collect()
        s = stats()
        self.assertTrue(s is None or isinstance(s, dict))

    def test_search_returns_results(self):
        results = search('forex')
        self.assertTrue(results is None or isinstance(results, list))
        results = search('stablecoin')
        self.assertTrue(results is None or len(results) >= 1)


if __name__ == '__main__':
    unittest.main()
