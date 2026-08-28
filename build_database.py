import sqlite3

conn = sqlite3.connect('stories.db')
cursor = conn.cursor()

cursor.execute('''
    CREATE TABLE IF NOT EXISTS stories (
        id INTEGER PRIMARY KEY,
        title TEXT,
        source TEXT
    )
''')

print("Database and table created!")

conn.commit()
conn.close()
