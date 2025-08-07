import os
import requests
from datetime import datetime, timedelta

def fetch_recent_news():
    api_key = os.getenv("NEWS_API_KEY")
    url = (
        "https://newsapi.org/v2/everything?"
        "q=stock&"
        "from={}&"
        "sortBy=publishedAt&"
        "language=en&"
        "pageSize=50&"
        "apiKey={}"
    ).format(
        (datetime.utcnow() - timedelta(days=2)).strftime("%Y-%m-%dT%H:%M:%SZ"),
        api_key
    )
    response = requests.get(url)
    data = response.json()
    return data.get("articles", [])