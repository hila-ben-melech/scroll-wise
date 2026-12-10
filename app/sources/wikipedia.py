import httpx

def fetch_random_article():
    response  = httpx.get("https://en.wikipedia.org/api/rest_v1/page/random/summary",
                          headers={"User-Agent": "ScrollWise/0.1 (https://github.com/YOUR-USERNAME/scroll-wise)"},
                          follow_redirects=True)
    data  = response.raise_for_status().json()
    title = data["title"]
    summary = data["extract"]
    link = data["content_urls"]["desktop"]["page"]

    print(title)
    print("-"*len(title))
    print(summary)
    print(f"Link - {link}")



if __name__ == "__main__":
    fetch_random_article()