import json, urllib.request, urllib.parse, xml.etree.ElementTree as ET
from datetime import datetime, timezone
from email.utils import parsedate_to_datetime
from html import unescape
import re

CATEGORIES = [
    ("Économie", "économie Maroc entreprises finances inflation budget"),
    ("Politique", "politique Maroc gouvernement parlement politiques publiques"),
    ("Sciences", "science technologie santé recherche innovation"),
    ("Géopolitique", "géopolitique relations internationales conflits diplomatie"),
    ("Géostratégie", "géostratégie énergie commerce maritime sécurité ressources"),
]

def clean(value):
    value = unescape(re.sub(r"<[^>]+>", " ", value or ""))
    return re.sub(r"\s+", " ", value).strip()

articles = []
for category, query in CATEGORIES:
    params = urllib.parse.urlencode({"q": query + " when:7d", "hl": "fr", "gl": "MA", "ceid": "MA:fr"})
    url = "https://news.google.com/rss/search?" + params
    request = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 YahyaFrenchNews/1.0"})
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            root = ET.fromstring(response.read())
        for item in root.findall("./channel/item")[:8]:
            title = clean(item.findtext("title"))
            link = (item.findtext("link") or "").strip()
            description = clean(item.findtext("description"))
            source = item.find("source")
            publisher = clean(source.text if source is not None else "Google Actualités")
            pub = item.findtext("pubDate") or ""
            try:
                date = parsedate_to_datetime(pub).astimezone(timezone.utc).strftime("%d/%m/%Y")
            except Exception:
                date = ""
            if title and link:
                articles.append({"category": category, "title": title, "description": description, "link": link, "publisher": publisher, "date": date})
    except Exception as exc:
        print(f"Flux {category} indisponible: {exc}")

payload = {"updatedAt": datetime.now(timezone.utc).isoformat(), "articles": articles}
with open("french-yahya/news.json", "w", encoding="utf-8") as output:
    json.dump(payload, output, ensure_ascii=False, indent=2)
print(f"{len(articles)} articles récupérés.")
if not articles:
    raise SystemExit("Aucun article récupéré : ne pas remplacer le fichier de données.")
