import os
from app.utils.news import fetch_recent_news
from app.utils.gpt import score_articles
from app.utils.tickers import extract_tickers
from app.utils.tracking import update_tracking, save_output_files
from app.utils.git import auto_push_to_github

def run_signal_scan():
    articles = fetch_recent_news()
    scored_articles = score_articles(articles)
    signals = extract_tickers(scored_articles)
    updated = update_tracking(signals)
    save_output_files(updated)
    auto_push_to_github()
    return "Scan complete"