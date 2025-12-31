import requests
from bs4 import BeautifulSoup

HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
        "AppleWebKit/537.36 (KHTML, like Gecko) "
        "Chrome/120.0 Safari/537.36"
    )
}

def scrape_samsung_news():
    """
    Scrapes latest Samsung Newsroom headlines.
    Always returns a list (never crashes).
    """
    url = "https://news.samsung.com/global"

    try:
        response = requests.get(url, headers=HEADERS, timeout=10)
        response.raise_for_status()
    except requests.RequestException as e:
        print(f"[WARN] Samsung news scrape failed: {e}")
        return []

    soup = BeautifulSoup(response.text, "html.parser")

    headlines = [
        h.text.strip()
        for h in soup.select("h2")[:5]
        if h.text.strip()
    ]

    return headlines
