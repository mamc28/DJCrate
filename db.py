import sqlite3

conn = sqlite3.connect("crates.db")
conn.row_factory = sqlite3.Row
cursor = conn.cursor()

def init_db():
    with conn:
        cursor.execute("CREATE TABLE IF NOT EXISTS tracks (id INTEGER PRIMARY KEY AUTOINCREMENT, name TEXT NOT NULL, artist TEXT NOT NULL, bpm REAL NOT NULL, camelot_key TEXT NOT NULL, genre TEXT NOT NULL, notes TEXT)")

def add_track(name, artist, bpm, camelot_key, genre, notes=None):
    with conn:
        cursor.execute("INSERT INTO tracks (name, artist, bpm, camelot_key, genre, notes) VALUES (?, ?, ?, ?, ?, ?)", (name, artist, bpm, camelot_key, genre, notes))
    return cursor.lastrowid

def list_tracks():
    cursor.execute("SELECT * FROM tracks ORDER BY name ASC")
    return cursor.fetchall()

