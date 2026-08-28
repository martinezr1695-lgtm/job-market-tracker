import sqlite3

conn = sqlite3.connect('jobs.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS jobs (
        id INTEGER PRIMARY KEY,
        company TEXT,
        role TEXT,
        location TEXT,
        raw_text TEXT
    )
''')

print("Jobs database and table created!")

conn.commit()
conn.close()
