import threading
import time
from typing import List, Dict


class HistoryStore:
    """Simple in-memory thread-safe store for download history (demo only)"""

    def __init__(self):
        self._lock = threading.Lock()
        self._items: List[Dict] = []

    def add(self, entry: Dict):
        with self._lock:
            entry_copy = dict(entry)
            entry_copy.setdefault("timestamp", int(time.time()))
            self._items.insert(0, entry_copy)
            # Keep the store bounded to last 500 items
            if len(self._items) > 500:
                self._items = self._items[:500]

    def list(self, limit: int = 50):
        with self._lock:
            return list(self._items[:limit])


history_store = HistoryStore()