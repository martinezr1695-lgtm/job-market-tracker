import sqlite3

conn = sqlite3.connect('jobs.db')
cursor = conn.cursor()

cursor.execute("SELECT company, role, location FROM jobs LIMIT 10")
rows = cursor.fetchall()

print("First 10 jobs in database:\n")
for row in rows:
    print(row)

cursor.execute("SELECT COUNT(*) FROM jobs")
total = cursor.fetchone()
print(f"\nTotal jobs in database: {total[0]}")

conn.close()
