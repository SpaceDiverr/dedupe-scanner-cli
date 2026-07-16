import pytest
from pathlib import Path
from src.algorithm import FileScanner, FileHasher, DuplicateFinder

def test_scanner(tmp_path):
    d = tmp_path / "testdir"
    d.mkdir()
    (d / "a.txt").write_text("hello")
    (d / "b.txt").write_text("world")
    sub = d / "sub"
    sub.mkdir()
    (sub / "c.txt").write_text("hello")
    scanner = FileScanner(d)
    files = scanner.scan()
    assert len(files) == 3
    sizes = {f['path'].name: f['size'] for f in files}
    assert sizes == {'a.txt': 5, 'b.txt': 5, 'c.txt': 5}

def test_scanner_ignore_extensions(tmp_path):
    d = tmp_path / "testdir"
    d.mkdir()
    (d / "a.txt").write_text("hello")
    (d / "b.tmp").write_text("world")
    scanner = FileScanner(d, ignore_extensions=['.tmp'])
    files = scanner.scan()
    assert len(files) == 1
    assert files[0]['path'].name == 'a.txt'

def test_hasher(tmp_path):
    f = tmp_path / "test.txt"
    f.write_text("hello")
    h = FileHasher.compute_hash(f)
    assert h == "2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824"

def test_hasher_nonexistent():
    assert FileHasher.compute_hash(Path("/nonexistent")) is None

def test_find_duplicates(tmp_path):
    d = tmp_path / "testdir"
    d.mkdir()
    (d / "a.txt").write_text("hello")
    (d / "b.txt").write_text("hello")
    (d / "c.txt").write_text("world")
    scanner = FileScanner(d)
    files = scanner.scan()
    groups = DuplicateFinder().find_duplicates(files)
    assert len(groups) == 1
    for paths in groups.values():
        assert len(paths) == 2
        assert {p.name for p in paths} == {"a.txt", "b.txt"}
