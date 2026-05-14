import requests
import xml.etree.ElementTree as ET
from ..db.database import connect
from ..db.models import now_iso
from .logger import log

def _parse_rss(xml_text: str):
    items = []
    try:
        root = ET.fromstring(xml_text)
    except Exception:
        return items

    for item in root.findall(".//item"):
        title = (item.findtext("title") or "").strip()
        link = (item.findtext("link") or "").strip()
        pub  = (item.findtext("pubDate") or "").strip()
        if title and link:
            items.append({"title": title, "url": link, "published": pub})
    return items

def ingest_rss(feed_url: str, limit: int = 12):
    try:
        r = requests.get(feed_url, timeout=12, headers={"User-Agent": "TruthLens/1.0"})
        r.raise_for_status()
        items = _parse_rss(r.text)[:limit]
    except Exception as e:
        log("WARN", "RSS_FAIL", f"{feed_url} :: {e}")
        return 0

    con = connect()
    cur = con.cursor()
    added = 0
    for it in items:
        cur.execute("SELECT 1 FROM live_articles WHERE url=?", (it["url"],))
        if cur.fetchone():
            continue
        cur.execute(
            "INSERT INTO live_articles(source,title,url,published_at,created_at) VALUES(?,?,?,?,?)",
            (feed_url, it["title"], it["url"], it["published"], now_iso())
        )
        added += 1
    con.commit()
    con.close()

    if added:
        log("INFO", "RSS_INGEST", f"{feed_url} added={added}")
    return added
