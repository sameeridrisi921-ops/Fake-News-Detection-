import threading
from ..config import RSS_FEEDS
from .ingestion import ingest_rss

class IngestionScheduler:
    def __init__(self, interval_sec=900):
        self.interval = interval_sec
        self._stop = threading.Event()
        self._thread = None

    def start(self):
        if self._thread and self._thread.is_alive():
            return
        self._thread = threading.Thread(target=self._run, daemon=True)
        self._thread.start()

    def stop(self):
        self._stop.set()

    def _run(self):
        while not self._stop.is_set():
            for feed in RSS_FEEDS:
                ingest_rss(feed, limit=10)
            self._stop.wait(self.interval)
