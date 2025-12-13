from bs4 import BeautifulSoup
import json, os

def extractText(html):
    soup = BeautifulSoup(html, "html.parser")
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()

    main = soup.find("main") or soup.find("article")
    text = main.get_text("\n") if main else soup.get_text("\n")

    lines = [l.strip() for l in text.split("\n") if len(l.strip()) > 30]
    return "\n".join(lines)

def processAllPages():
    os.makedirs("data/cleaned", exist_ok=True)

    for file in os.listdir("data/pages"):
        with open(f"data/pages/{file}", encoding="utf-8") as f:
            page = json.load(f)

        cleaned = extractText(page["html"])
        if len(cleaned) < 100:
            continue

        with open(f"data/cleaned/{file.replace('.json','.txt')}", "w", encoding="utf-8") as out:
            out.write(cleaned)
