import sqlite3
import requests
from bs4 import BeautifulSoup

response = requests.get('https://news.ycombinator.com/')
soup = BeautifulSoup(response.text, 'html.parser')
titles = soup.find_all('span', class_='titleline')

conn = sqlite3.connect('stories.db')
cursor = conn.cursor()

for title in titles[:5]:
    story_title = title.get_text()
    cursor.execute("INSERT INTO stories (title, source) VALUES (?, ?)", (story_title, 'HackerNews'))
    print(f"Saved: {story_title}")

conn.commit()
conn.close()

print("\nAll stories saved to database!")
