# db.py
import sqlite3
from datetime import datetime
DB = "events.db"

def init_db():
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS events
                 (id INTEGER PRIMARY KEY, timestamp TEXT, prompt TEXT, status TEXT, reason TEXT, response TEXT)''')
    conn.commit()
    conn.close()

def log_event(prompt, status, reason, response=None):
    conn = sqlite3.connect(DB)
    c = conn.cursor()
    c.execute("INSERT INTO events (timestamp,prompt,status,reason,response) VALUES (?,?,?,?,?)",
              (datetime.utcnow().isoformat(), prompt, status, reason, response))
    conn.commit()
    conn.close()
