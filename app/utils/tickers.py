import re

def extract_tickers(scored_articles):
    tickers = []
    for article in scored_articles:
        matches = re.findall(r"\b[A-Z]{2,5}\b", article["title"] + " " + (article["description"] or ""))
        for m in matches:
            tickers.append({
                "ticker": m,
                "score": article["score"],
                "url": article["url"],
                "publishedAt": article["publishedAt"]
            })
    return tickers