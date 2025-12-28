import sqlite3

def setup_database(db):
    conn=sqlite3.connect(db)
    c=conn.cursor()
    c.execute('CREATE TABLE IF NOT EXISTS weather_data (id INTEGER PRIMARY KEY, city TEXT, temp REAL)')
    conn.commit(); conn.close()