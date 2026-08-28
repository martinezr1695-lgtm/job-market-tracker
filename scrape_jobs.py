import requests
import sqlite3
from bs4 import BeautifulSoup

response = requests.get('https://news.ycombinator.com/item?id=49156683')
soup = BeautifulSoup(response.text, 'html.parser')

comments = soup.find_all('div', class_='commtext')

print(f"Found {len(comments)} comments\n")

conn = sqlite3.connect('jobs.db')
cursor = conn.cursor()

def is_valid_job(company, role, location):
    if not company or not role or not location:
        return False
    if role.lower().startswith('http'):
        return False
    if location.startswith('/') or any(c in location for c in ['^', '$', '(?']):
        return False
    if len(role) > 120 or len(location) > 80:
        return False
    return True

saved_count = 0
skipped_count = 0

for comment in comments:
    text = comment.get_text()
    parts = text.split('|')

    if len(parts) >= 3:
        company = parts[0].strip()
        role = parts[1].strip()
        location = parts[2].strip()

        if is_valid_job(company, role, location):
            comment_row = comment.find_parent('tr', class_='athing')
            comment_id = comment_row['id'] if comment_row else None
            url = f'https://news.ycombinator.com/item?id={comment_id}' if comment_id else None

            cursor.execute(
                "INSERT INTO jobs (company, role, location, raw_text, url) VALUES (?, ?, ?, ?, ?)",
                (company, role, location, text, url)
            )
            saved_count += 1
        else:
            skipped_count += 1

conn.commit()
conn.close()

print(f"Saved {saved_count} jobs to database!")
print(f"Skipped {skipped_count} postings that didn't match the expected format")