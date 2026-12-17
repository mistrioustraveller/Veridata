import sqlite3
from contextlib import closing

def search_catalog(query, category, seed):
    # Isolated demonstration database; never presents sample inventory as verified.
    with closing(sqlite3.connect(":memory:")) as conn:
        conn.row_factory = sqlite3.Row
        conn.execute("CREATE TABLE datasets(id INTEGER PRIMARY KEY, name TEXT NOT NULL, category TEXT NOT NULL, records INTEGER NOT NULL CHECK(records >= 0))")
        conn.executemany("INSERT INTO datasets VALUES (:id,:name,:category,:records)", seed)
        rows = conn.execute("SELECT * FROM datasets WHERE instr(lower(name || ' ' || category), lower(?)) > 0 AND (? = '' OR lower(category) = lower(?)) ORDER BY id", (query, category, category))
        return [dict(row) for row in rows]
