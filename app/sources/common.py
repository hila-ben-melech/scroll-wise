import unicodedata
import re

HEADERS = {"User-Agent": "ScrollWise/0.1 (https://github.com/hila-ben-melech/scroll-wise)"}

def print_article(title, summary, link):
    print(title)
    print("-" * len(title))
    print(summary)
    print(f"Link - {link}")
    print()

def clean_title(title):
    result = unicodedata.normalize("NFKC", title)
    result = re.sub(r"#[A-Za-z]\w*", "", result)
    result = " ".join(result.split())
    return result
