import httpx
from datetime import date

HEADERS = {"User-Agent": "ScrollWise/0.1 (https://github.com/hila-ben-melech/scroll-wise)"}
BASE_URL = "https://en.wikipedia.org/api/rest_v1"

def print_article(title, summary, link):
    print(title)
    print("-" * len(title))
    print(summary)
    print(f"Link - {link}")


def fetch_random_article():
    response  = httpx.get(f"{BASE_URL}/page/random/summary",
                          headers=HEADERS,
                          follow_redirects=True)
    data  = response.raise_for_status().json()
    title = data["title"]
    summary = data["extract"]
    link = data["content_urls"]["desktop"]["page"]

    print_article(title, summary, link)


def fetch_featured():
    today = date.today()
    formatted_date = today.strftime("%Y/%m/%d")

    response = httpx.get(
        f"{BASE_URL}/feed/featured/{formatted_date}",
        headers=HEADERS,
        follow_redirects=True,)
    data = response.raise_for_status().json()

    # Today's featured article (not every day or language has one)
    tfa = data.get("tfa")
    if tfa:
        print_article(
            tfa["titles"]["normalized"],
            tfa["extract"],
            tfa["content_urls"]["desktop"]["page"],
        )
    else:
        print("No featured article today.")

    print()
    print("On this day")
    print("-----------")
    events = data.get("onthisday", [])
    for event in events[:3]:
        print(f"{event['year']} – {event['text']}")


if __name__ == "__main__":
    fetch_random_article()
    fetch_featured()
