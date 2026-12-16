import httpx
import feedparser
from app.sources.common import HEADERS, clean_title, print_article

FEEDS = {
    "Computational Biology": "https://www.sciencedaily.com/rss/computers_math/computational_biology.xml",
    "Strange & Offbeat": "https://www.sciencedaily.com/rss/strange_offbeat.xml",
}


def fetch_feed(url):
    response = httpx.get(url, headers=HEADERS, follow_redirects=True)
    response.raise_for_status()
    feed = feedparser.parse(response.text)

    for entry in feed.entries[:3]:
        print_article(clean_title(entry.title), entry.summary, entry.link)


if __name__ == "__main__":
    for name, url in FEEDS.items():
        print(f"=== {name} ===")
        print()
        fetch_feed(url)