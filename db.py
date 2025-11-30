import sqlite3
import json
import os

class Database:
    def __init__(self, path=None):
        if path is None:
            root = os.path.dirname(os.path.abspath(__file__))
            self.path = os.path.join(root, "review.db")
        else:
            self.path = path
        self._init()


    def _init(self):
        with sqlite3.connect(self.path) as conn:
            conn.execute("""
            CREATE TABLE IF NOT EXISTS agent_outputs (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                pr_number INTEGER,
                agent_name TEXT,
                output_data TEXT,
                created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
            )
            """)
            conn.commit()

    def save_agent_output(self, pr_number, agent_name, data):
        with sqlite3.connect(self.path) as conn:
            conn.execute("""
            INSERT INTO agent_outputs (pr_number, agent_name, output_data)
            VALUES (?, ?, ?)
            """, (pr_number, agent_name, json.dumps(data)))
            conn.commit()
