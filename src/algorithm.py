"""Алгоритмическое ядро: сканирование, хеширование, поиск дубликатов."""
import hashlib
from collections import defaultdict
from pathlib import Path
from typing import List, Dict, Any, Optional

class FileScanner:
    """Сканер директорий."""
    def __init__(self, root_path: Path, ignore_extensions: List[str] = None):
        self.root_path = Path(root_path).resolve()
        self.ignore_extensions = set(ignore_extensions or [])

    def scan(self) -> List[Dict[str, Any]]:
        if not self.root_path.exists() or not self.root_path.is_dir():
            raise ValueError(f"Указанный путь не является директорией: {self.root_path}")
        files = []
        for entry in self.root_path.rglob('*'):
            if entry.is_file() and entry.suffix.lower() not in self.ignore_extensions:
                files.append({'path': entry, 'size': entry.stat().st_size})
        return files

class FileHasher:
    """Вычисление SHA-256 хеша."""
    CHUNK_SIZE = 8192
    @classmethod
    def compute_hash(cls, file_path: Path) -> Optional[str]:
        try:
            sha256 = hashlib.sha256()
            with open(file_path, 'rb') as f:
                while chunk := f.read(cls.CHUNK_SIZE):
                    sha256.update(chunk)
            return sha256.hexdigest()
        except (IOError, OSError):
            return None



class DuplicateFinder:
    """Поиск дубликатов (размер → SHA-256)."""
    def __init__(self):
        self._hasher = FileHasher()

    def find_duplicates(self, files: List[Dict[str, Any]]) -> Dict[str, List[Path]]:
        size_groups = defaultdict(list)
        for f in files:
            size_groups[f['size']].append(f['path'])

        hash_groups = defaultdict(list)
        for size, paths in size_groups.items():
            if len(paths) < 2:
                continue
            for path in paths:
                digest = self._hasher.compute_hash(path)
                if digest is not None:
                    hash_groups[digest].append(path)

        return {h: paths for h, paths in hash_groups.items() if len(paths) > 1}