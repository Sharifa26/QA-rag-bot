import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import json, os

def isValidUrl(baseUrl, newUrl):
    if urlparse(baseUrl).netloc != urlparse(newUrl).netloc:
        return False
    if newUrl.startswith(("mailto:", "tel:", "#")):
        return False
    if any(x in newUrl.lower() for x in ["login", "signup", "cart", "privacy"]):
        return False
    return True

def crawlWebsite(baseUrl, maxPages=8):
    os.makedirs("data/pages", exist_ok=True)

    visited = set()
    queue = [baseUrl]

    while queue and len(visited) < maxPages:
        url = queue.pop(0)
        if url in visited:
            continue

        print("Crawling:", url)
        response = requests.get(url, headers={"User-Agent": "Mozilla/5.0"}, timeout=10)
        soup = BeautifulSoup(response.text, "html.parser")

        pageId = len(visited)
        with open(f"data/pages/{pageId}.json", "w", encoding="utf-8") as f:
            json.dump({
                "url": url,
                "title": soup.title.string if soup.title else "",
                "html": response.text
            }, f)

        visited.add(url)

        for link in soup.find_all("a", href=True):
            nextUrl = urljoin(url, link["href"])
            if isValidUrl(baseUrl, nextUrl) and nextUrl not in visited:
                queue.append(nextUrl)

    return visited
