import os
import requests
from dotenv import load_dotenv

load_dotenv()
API_KEY = os.getenv("SEMANTIC_SCHOLAR_API_KEY")

HEADERS = {
    "x-api-key": API_KEY,
    "Content-Type": "application/json"
}

BASE_URL = "https://api.semanticscholar.org/graph/v1/paper/search"

def fetch_articles(topic, max_results=5):
    print(f"\n[Semantic Scholar] Searching for academic articles on: {topic}")

    params = {
        "query": topic,
        "limit": max_results,
        "fields": "title,url,abstract"
    }

    try:
        response = requests.get(BASE_URL, headers=HEADERS, params=params)
        response.raise_for_status()
        data = response.json()

        papers = data.get("data", [])
        if not papers:
            print("[!] No papers found.")
            return []

        articles = []
        for paper in papers:
            title = paper.get("title", "Untitled")
            url = paper.get("url", "No URL available")
            abstract = paper.get("abstract", "No abstract available")

            if abstract and url:
                articles.append((title, url, abstract))

        print(f"[+] Retrieved {len(articles)} academic articles.")
        return articles

    except requests.RequestException as e:
        print(f"[ERROR] Failed to fetch articles: {e}")
        return []
