import json
from pathlib import Path
from src.algorithm import FileScanner, DuplicateFinder

def test_integration_full_cycle():
    test_dir = Path(__file__).parent.parent / "data" / "sample_files"
    scanner = FileScanner(test_dir)
    files = scanner.scan()
    groups = DuplicateFinder().find_duplicates(files)
    expected_file = Path(__file__).parent.parent / "data" / "expected_output.json"
    with open(expected_file) as f:
        expected = json.load(f)
    found = {}
    for h, paths in groups.items():
        found[h] = [str(p.relative_to(test_dir.parent)) for p in paths]
    for h, expected_paths in expected.items():
        assert h in found
        assert set(found[h]) == set(expected_paths)
