"""Rebuild the local search index from the Markdown source of truth."""
import sqlite3
from pathlib import Path

with sqlite3.connect("notes.sqlite") as db:
    db.execute("CREATE VIRTUAL TABLE IF NOT EXISTS notes USING fts5(path, content)")
    db.execute("DELETE FROM notes")
    for path in sorted(Path(".").glob("*/*.md")):
        db.execute("INSERT INTO notes VALUES (?, ?)", (str(path), path.read_text(encoding="utf-8-sig")))
    print("Indexed", db.execute("SELECT count(*) FROM notes").fetchone()[0], "documents")
