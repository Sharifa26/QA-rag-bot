import requests
from bs4 import BeautifulSoup
from urllib.parse import urljoin, urlparse
import os
import json

os.makedirs("data/pages", exist_ok=True)

def is_same_domain(base_url, new_url):
    """Check if both URLs are on the same domain"""
    return urlparse(base_url).netloc == urlparse(new_url).netloc

def is_valid_url(base_url, url):
    parsed = urlparse(url)

    # same domain only
    if parsed.netloc != urlparse(base_url).netloc:
        return False

    # skip anchors, mailto, tel
    if url.startswith(("mailto:", "tel:", "#")):
        return False

    # skip common unwanted paths
    blocked_keywords = [
        "login", "signup", "register", "cart",
        "checkout", "privacy", "terms", "cookie"
    ]
    if any(bad in url.lower() for bad in blocked_keywords):
        return False

    # skip non-html files
    blocked_ext = (".jpg", ".png", ".pdf", ".zip", ".mp4", ".svg")
    if url.lower().endswith(blocked_ext):
        return False

    return True


def crawl_website(base_url, max_pages=20):
    visited = set()
    to_visit = [base_url]

    while to_visit and len(visited) < max_pages:
        url = to_visit.pop(0)

        if url in visited:
            continue

        print(f"Crawling: {url}")

        try:
            response = requests.get(
                url,
                timeout=10,
                headers={"User-Agent": "Mozilla/5.0"}
            )
            soup = BeautifulSoup(response.text, "html.parser")
        except Exception as e:
            print(f"Failed: {e}")
            continue

        title = soup.title.string.strip() if soup.title else "No Title"

        # Save page
        save_path = f"data/pages/{len(visited)}.json"
        with open(save_path, "w", encoding="utf-8") as f:
            json.dump({
                "url": url,
                "title": title,
                "html": response.text
            }, f, indent=2)

        visited.add(url)

        for link in soup.find_all("a", href=True):
            new_url = urljoin(url, link["href"])

            if (
                is_valid_url(base_url, new_url)
                and new_url not in visited
            ):
                to_visit.append(new_url)

    print(f"\nFinished crawling {len(visited)} pages.")
