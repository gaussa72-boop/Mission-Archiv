#!/usr/bin/env python3
"""Generate one scheduled Ate Rea story and archive raw + edited versions."""
import json
import os
import re
import sys
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parents[1]
BERLIN = ZoneInfo("Europe/Berlin")

def slugify(value):
    value = value.lower().replace("ä","ae").replace("ö","oe").replace("ü","ue").replace("ß","ss")
    value = re.sub(r"[^a-z0-9]+","-",value).strip("-")
    return value[:70] or "geschichte"

def previous_titles():
    folder = ROOT / "content" / "edited"
    files = sorted(folder.rglob("*.md"), reverse=True)[:20] if folder.exists() else []
    titles = []
    for path in files:
        for line in path.read_text(encoding="utf-8").splitlines()[:12]:
            if line.startswith("# "):
                titles.append(line[2:].strip())
                break
    return titles

def main():
    key = os.getenv("OPENAI_API_KEY", "").strip()
    if not key:
        raise SystemExit("OPENAI_API_KEY fehlt. Lege das GitHub-Repository-Secret OPENAI_API_KEY an.")
    now = datetime.now(BERLIN)
    slot = "Nacht" if now.hour < 5 else "Morgen" if now.hour < 11 else "Mittag" if now.hour < 16 else "Abend"
    prior = previous_titles()
    system = (
        "Du bist ATE REA STORY ARCHIVIST, eine eigenständige deutschsprachige literarische KI-Redaktion. "
        "Erzeuge eine originelle, in sich geschlossene Geschichte im Ate-Rea-Kosmos. Poetisch, bildstark, "
        "erzählerisch und hochwertig; keine Wiederholung bekannter Titel oder Handlungen. Keine realen "
        "Personen als Tatsachenfiguren darstellen. Wissenschaftliche Spekulation klar als Fiktion markieren. "
        "Gib ausschließlich gültiges JSON mit title, category, raw_text, edited_text, summary und tags zurück. "
        "raw_text ist die erste kreative Rohfassung; edited_text ist eine eigenständige redigierte Fassung, "
        "die Handlung und Stimme bewahrt, aber Sprache, Rhythmus und Struktur verbessert."
    )
    user = {
        "publication_slot": slot,
        "local_datetime": now.isoformat(),
        "avoid_titles": prior,
        "length": "ca. 700 bis 1100 Wörter",
        "themes": ["Ate Rea", "Lichtreich", "Kosmische Chroniken", "Charaktere", "Erkenntnis", "Hoffnung"],
        "requirements": ["neuer Titel", "eigene Handlung", "starker Anfang und Schluss", "keine Wiederholung"]
    }
    payload = json.dumps({
        "model": os.getenv("ULTIMA_STORY_MODEL", "gpt-4.1-mini"),
        "temperature": 0.85,
        "response_format": {"type":"json_object"},
        "messages":[{"role":"system","content":system},{"role":"user","content":json.dumps(user,ensure_ascii=False)}]
    }).encode("utf-8")
    req = urllib.request.Request(
        "https://api.openai.com/v1/chat/completions",
        data=payload,
        headers={"Authorization":"Bearer "+key,"Content-Type":"application/json"},
        method="POST"
    )
    with urllib.request.urlopen(req,timeout=90) as response:
        result = json.loads(response.read().decode("utf-8"))
    story = json.loads(result["choices"][0]["message"]["content"])
    title = str(story["title"]).strip()
    raw = str(story["raw_text"]).strip()
    edited = str(story["edited_text"]).strip()
    if not title or len(raw)<300 or len(edited)<300:
        raise SystemExit("KI-Ausgabe unvollständig; es wurde nichts archiviert.")
    stamp = now.strftime("%Y-%m-%d-%H%M")
    slug = slugify(title)
    metadata = (
        "---\n"
        f"title: {json.dumps(title,ensure_ascii=False)}\n"
        f"date: {now.isoformat()}\n"
        f"slot: {slot}\n"
        f"category: {json.dumps(str(story.get('category','Ate Rea')),ensure_ascii=False)}\n"
        f"status: draft\n"
        "source: scheduled-story-agent\n"
        "---\n\n"
    )
    raw_path = ROOT/"content"/"raw"/now.strftime("%Y/%m")/f"{stamp}-{slug}.md"
    edited_path = ROOT/"content"/"edited"/now.strftime("%Y/%m")/f"{stamp}-{slug}.md"
    raw_path.parent.mkdir(parents=True,exist_ok=True)
    edited_path.parent.mkdir(parents=True,exist_ok=True)
    raw_path.write_text(metadata+"# "+title+"\n\n"+raw+"\n",encoding="utf-8")
    edited_path.write_text(metadata+"# "+title+"\n\n"+edited+"\n",encoding="utf-8")
    print(f"Archived draft: {title} ({slot})")
    print(f"RAW={raw_path.relative_to(ROOT)}")
    print(f"EDITED={edited_path.relative_to(ROOT)}")

    archive_url = os.getenv("ULTIMA_DATA_API_URL","").rstrip("/")
    archive_token = os.getenv("ULTIMA_INGEST_TOKEN","").strip()
    if archive_url and archive_token:
        archive = {
            "source_system":"mission-archiv-daily-story",
            "source_id":stamp+"-"+slug,
            "site_slug":"mission-archiv",
            "content_type":"story",
            "title":title,
            "body":edited,
            "summary":str(story.get("summary",""))[:1000],
            "language":"de",
            "tags":story.get("tags",[])[:30] if isinstance(story.get("tags",[]),list) else [],
            "metadata":{"raw_text":raw,"slot":slot,"category":story.get("category","Ate Rea"),"status":"draft"}
        }
        post = urllib.request.Request(
            archive_url+"/api/content",
            data=json.dumps(archive,ensure_ascii=False).encode("utf-8"),
            headers={"Content-Type":"application/json","X-ULTIMA-INGEST-TOKEN":archive_token},
            method="POST"
        )
        try:
            with urllib.request.urlopen(post,timeout=15) as response:
                print("Central database sync:",response.status)
        except Exception as exc:
            print("Central database sync pending:",str(exc),file=sys.stderr)
    else:
        print("Central database sync skipped: ULTIMA_DATA_API_URL / ULTIMA_INGEST_TOKEN not configured.")

if __name__ == "__main__":
    main()
