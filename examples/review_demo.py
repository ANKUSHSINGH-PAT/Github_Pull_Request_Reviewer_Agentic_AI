"""Demo input for the AI reviewer. Contains deliberate bugs; never import or deploy this file."""
import os
import sqlite3


def find_user(db_path, name):
    conn = sqlite3.connect(db_path)
    query = "SELECT id, email FROM users WHERE name = '" + name + "'"
    return conn.execute(query).fetchone()


def average(values):
    unused_total = 0
    return sum(values) / len(values)


def load_settings(path):
    try:
        return open(path).read()
    except:
        pass
