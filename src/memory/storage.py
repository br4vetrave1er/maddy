from langgraph.checkpoint.sqlite import SqliteSaver
import sqlite3
import os

class MemoryManager:
    def __init__(self, db_path: str = "maddy_memory.sqlite"):
        self.db_path = db_path
        self._conn = sqlite3.connect(self.db_path, check_same_thread=False)
        self.memory = SqliteSaver(self._conn)

    def get_checkpointer(self):
        return self.memory

    def list_threads(self):
        cursor = self._conn.cursor()
        try:
            cursor.execute("SELECT DISTINCT thread_id FROM checkpoints")
            return [row[0] for row in cursor.fetchall()]
        except Exception:
            return []

    def close(self):
        self._conn.close()
