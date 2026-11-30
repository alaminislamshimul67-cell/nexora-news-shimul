import json, urllib.request, urllib.parse, xml.etree.ElementTree as ET
from datetime import datetime, timezone

QUERIES = {
    "Top": "latest top news",
    "World": "world news",
    "Bangladesh": "Bangladesh news",
    "Technology": "technology news",
    "Science": "science discoveries",
    "Business": "business news",
    "Health": "health news",
}
def fetch(query):
    params = urllib.parse.urlencode({"q": query, "hl": "en-US", "gl": "US", "ceid": "US:en"})
    url = "https://news.google.com/rss/search?" + params
    req = urllib.request.Request(url, headers={"User-Agent":"Mozilla/5.0 (compatible; NexoraNewsBot/1.0)"})
    with urllib.request.urlopen(req, timeout=25) as response:
        data = response.read()
    root = ET.fromstring(data)
    items = []
    for item in root.findall(".//item")[:20]:
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        desc = item.findtext("description") or ""
        # RSS description is HTML; strip tags conservatively.
        import re, html
        desc = html.unescape(re.sub(r"<[^>]+>", " ", desc))
        desc = re.sub(r"\s+", " ", desc).strip()[:220]
        source_node = item.find("source")
        source = (source_node.text if source_node is not None else "Google News") or "Google News"
        if title and link:
            items.append({"title": title, "link": link, "description": desc, "source": source})
    return items

result = {"updatedAt": datetime.now(timezone.utc).isoformat(), "categories": {}}
for category, query in QUERIES.items():
    try:
        result["categories"][category] = fetch(query)
    except Exception as exc:
        print(f"Could not update {category}: {exc}")
        result["categories"][category] = []
with open("news.json", "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=2)
print("Updated news.json:", {k: len(v) for k,v in result["categories"].items()})
