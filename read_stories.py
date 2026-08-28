import sqlite3

conn = sqlite3.connect('stories.db')
cursor = conn.cursor()

cursor.execute("SELECT * FROM stories")
rows = cursor.fetchall()

print("Stories in database:")
for row in rows:
    print(row)

conn.close()
