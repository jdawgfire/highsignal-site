import openai
import os

openai.api_key = os.getenv("OPENAI_API_KEY")

def score_articles(articles):
    results = []
    for article in articles:
        content = f"{article['title']}\n{article['description'] or ''}"
        messages = [{"role": "user", "content": f"Score this news article for trading signals (high +10, low -10, neutral 0): {content}"}]
        try:
            response = openai.ChatCompletion.create(model="gpt-4", messages=messages)
            score = int(response.choices[0].message.content.strip())
            results.append({**article, "score": score})
        except Exception:
            continue
    return results