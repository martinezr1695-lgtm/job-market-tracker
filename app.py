from flask import Flask, render_template, request
import sqlite3
from collections import Counter

app = Flask(__name__)

def get_db_connection():
    conn = sqlite3.connect('jobs.db')
    conn.row_factory = sqlite3.Row
    return conn

def extract_skills(text):
    if not text:
        return []
    
    text_lower = text.lower()
    skills = ['python', 'javascript', 'java', 'c++', 'c#', 'ruby', 'php', 'go', 'rust', 'kotlin', 'sql', 'postgresql', 'mysql', 'mongodb', 'react', 'vue', 'angular', 'nodejs', 'django', 'flask', 'aws', 'azure', 'docker', 'kubernetes', 'git', 'linux']
    
    found_skills = []
    for skill in skills:
        if skill in text_lower:
            found_skills.append(skill)
    
    return found_skills

def get_trending_skills(jobs):
    all_skills = []
    for job in jobs:
        skills = extract_skills(job['raw_text'])
        all_skills.extend(skills)
    
    skill_counts = Counter(all_skills)
    return skill_counts.most_common(15)
@app.route('/')
def index():
    conn = get_db_connection()
    cursor = conn.cursor()
    
    # Get the selected skill from query params
    selected_skill = request.args.get('skill', None)
    
    cursor.execute('SELECT * FROM jobs ORDER BY id DESC')
    all_jobs = cursor.fetchall()
    
    # Filter jobs if a skill is selected
    if selected_skill:
        filtered_jobs = [job for job in all_jobs if selected_skill.lower() in job['raw_text'].lower()]
    else:
        filtered_jobs = all_jobs
    
    total_jobs = len(all_jobs)
    cursor.execute('SELECT COUNT(DISTINCT company) FROM jobs')
    total_companies = cursor.fetchone()[0]
    
    # Get trending skills from ALL jobs
    trending_skills = get_trending_skills(all_jobs)
    total_skills = len(trending_skills)
    
    # Show recent filtered jobs
    recent_jobs = filtered_jobs[:12]
    
    conn.close()
    
    stats = {
        'total_jobs': total_jobs,
        'total_companies': total_companies,
        'total_skills': total_skills
    }
    
    return render_template('index.html', jobs=recent_jobs, stats=stats, trending_skills=trending_skills, selected_skill=selected_skill)