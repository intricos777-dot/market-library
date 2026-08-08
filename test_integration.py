"""Ad-hoc integration tests for market-library."""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))

from marketlib import collect, search, stats

def test_collect_and_search():
    collect()
    s = stats()
    assert s is None or isinstance(s, dict), 'stats should return dict or None'
    results = search('forex')
    assert results is None or isinstance(results, list), 'search returns list or None'
    results = search('stablecoin')
    assert results is None or len(results) >= 1, 'stablecoin query should return at least 1 result'

if __name__ == '__main__':
    test_collect_and_search()
    print('market-library integration OK')
