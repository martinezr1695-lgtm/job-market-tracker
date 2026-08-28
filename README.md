# Job Market Tracker

A real-time job market analytics tool that scrapes job postings, analyzes trending skills, and visualizes labor market insights.

**[🔗 Live Demo](https://job-market-tracker-vcn9.onrender.com)**

## Overview

Job Market Tracker automatically collects job postings from HackerNews "Who is hiring" threads, extracts key information and required skills, stores everything in a database, and displays trending skills and recent opportunities.

## Features

✅ **Automated Web Scraper** — Parses HackerNews (387 comments → 214 real job postings)  
✅ **Skill Extraction** — AI-powered skill detection from job descriptions  
✅ **SQLite Database** — Persistent storage of 200+ postings  
✅ **Live Dashboard** — Real-time display of trending skills  
✅ **Production Deployment** — Live on Render  

## Tech Stack

- **Backend**: Python 3, Flask
- **Scraping**: BeautifulSoup4, Requests
- **Database**: SQLite3
- **Frontend**: HTML5, CSS3, Jinja2
- **Deployment**: Render

## Quick Start

```bash
git clone https://github.com/martinezr1695-lgtm/job-market-tracker
cd job-market-tracker
pip install -r requirements.txt
python3 app.py
```

## Key Skills Demonstrated

- Web scraping with BeautifulSoup
- SQLite database design
- Flask backend development
- Production deployment (Render)
- Data analysis & trend detection

## Results

- 📊 **214 real job postings** parsed
- 🎯 **15 trending skills** identified
- 🌍 **Live app** at https://job-market-tracker-vcn9.onrender.com

Built by [Robert Martinez](https://github.com/martinezr1695-lgtm)
