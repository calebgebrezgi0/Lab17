"""
Program Name: API Script
Author: Caleb Gebrezgi
Purpose: Refactor the script to make it robust and handle this real-world data issue.
Starter Code: hn_submissions.py from Python Crash Course
Date: December 17, 2026
"""

from operator import itemgetter

import requests

url = "https://hacker-news.firebaseio.com/v0/topstories.json"
r = requests.get(url)
print(f"Status code: {r.status_code}")