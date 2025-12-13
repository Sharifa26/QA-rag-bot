from bs4 import BeautifulSoup
import json
import os

os.makedirs("data/cleaned", exist_ok=True)

def clean_html(html):
    soup = BeautifulSoup(html, "html.parser")

    # Remove only truly non-content tags
    for tag in soup(["script", "style", "noscript"]):
        tag.decompose()

    # Prefer main content if available
    main = soup.find("main") or soup.find("article")
    if main:
        text = main.get_text(separator="\n")
    else:
        text = soup.get_text(separator="\n")

    # Clean lines (keep meaningful ones)
    cleaned_lines = []
    for line in text.split("\n"):
        line = line.strip()
        if len(line) > 30:  # IMPORTANT: skip noise
            cleaned_lines.append(line)

    return "\n".join(cleaned_lines)


def process_all_pages():
    pages_folder = "data/pages"
    cleaned_folder = "data/cleaned"

    for file in os.listdir(pages_folder):
        if not file.endswith(".json"):
            continue

        with open(os.path.join(pages_folder, file), "r", encoding="utf-8") as f:
            page = json.load(f)

        cleaned_text = clean_html(page["html"])

        if not cleaned_text or len(cleaned_text) < 100:
            print(f"Skipped {file} (no meaningful content)")
            continue

        save_path = os.path.join(cleaned_folder, file.replace(".json", ".txt"))
        with open(save_path, "w", encoding="utf-8") as f:
            f.write(cleaned_text)

        print(f"Cleaned: {file} | chars: {len(cleaned_text)}")

    print("\nAll pages cleaned successfully!")
