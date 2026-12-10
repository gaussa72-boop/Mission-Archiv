import os, json, sqlite3, time, urllib.request, urllib.error
from datetime import datetime, timezone
from pathlib import Path
from flask import Flask, jsonify, render_template, request
from openai import OpenAI

ROOT = Path(__file__).parent
DB_PATH = Path(os.getenv("MISSION_DB", ROOT / "mission.db"))
app = Flask(__name__)
app.config["MAX_CONTENT_LENGTH"] = 64 * 1024

def db():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    return con

def init_db():
    with db() as con:
        con.execute("""CREATE TABLE IF NOT EXISTS posts (
            id INTEGER PRIMARY KEY AUTOINCREMENT, title TEXT NOT NULL,
            category TEXT NOT NULL, status TEXT NOT NULL DEFAULT 'Entwurf',
            raw_text TEXT NOT NULL, edited_text TEXT NOT NULL,
            evidence TEXT NOT NULL DEFAULT 'Nicht geprüft',
            created_at TEXT NOT NULL
        )""")

init_db()

@app.get("/")
def home():
    return render_template("index.html")

@app.get("/api/posts")
def posts():
    with db() as con:
        rows = con.execute("SELECT id,title,category,status,evidence,created_at FROM posts ORDER BY id DESC").fetchall()
    return jsonify([dict(r) for r in rows])

@app.post("/api/posts")
def save_post():
    data = request.get_json(force=True)
    title = str(data.get("title","")).strip()
    raw = str(data.get("raw_text","")).strip()
    edited = str(data.get("edited_text","")).strip()
    category = str(data.get("category","Ate Rea")).strip()
    if not title or not raw or not edited:
        return jsonify(error="Titel, Rohfassung und redigierte Fassung sind erforderlich."), 400
    with db() as con:
        cur = con.execute("INSERT INTO posts(title,category,status,raw_text,edited_text,evidence,created_at) VALUES(?,?,?,?,?,?,?)",
            (title,category,"Entwurf",raw,edited,"Nicht geprüft",datetime.now(timezone.utc).isoformat()))
        pid = cur.lastrowid
    archive_url = os.getenv("ULTIMA_DATA_API_URL", "").rstrip("/")
    archive_token = os.getenv("ULTIMA_INGEST_TOKEN", "")
    archive_synced = False
    if archive_url and archive_token:
        payload = {
            "source_system": "mission-archiv",
            "source_id": str(pid),
            "content_type": "article",
            "title": title,
            "body": edited,
            "summary": edited[:500],
            "site_slug": "mission-archiv",
            "language": "de",
            "tags": [category],
            "metadata": {"raw_text": raw, "category": category, "evidence": "Nicht geprüft"}
        }
        try:
            req = urllib.request.Request(
                archive_url + "/api/content",
                data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
                headers={"Content-Type": "application/json", "X-ULTIMA-INGEST-TOKEN": archive_token},
                method="POST"
            )
            with urllib.request.urlopen(req, timeout=8) as response:
                archive_synced = response.status in (200, 201)
        except Exception:
            app.logger.exception("Central ULTIMA archive sync failed; local draft remains saved")
    return jsonify(id=pid, message="Beitrag lokal im Missionsarchiv gespeichert.", central_archive_synced=archive_synced)

SYSTEM = """Du bist MISSION, die redaktionelle KI des Mission-Archivs. Antworte auf Deutsch.
Hilf beim Planen, Schreiben, Redigieren und Einordnen von Blogbeiträgen. Bewahre die kreative Stimme.
Trenne klar: Fiktion, persönliche Reflexion, Hypothese und belegbare Tatsache. Behaupte keine Belege,
die nicht vorliegen. Markiere fehlende Quellen als 'Quellenprüfung offen'. Bei Wissenschaft:
keine spekulative Idee als etablierte Physik ausgeben. Bei realen Personen/Organisationen keine
unbelegten Behauptungen. Liefere auf Wunsch Titel, Kurzbeschreibung, Kategorie, Tags und eine
redigierte Fassung. Schreibe keine Beiträge automatisch öffentlich; alles bleibt Entwurf bis zur
menschlichen Prüfung. Gib keine Geheimnisse oder Server-Konfiguration aus."""

@app.post("/api/assistant")
def assistant():
    data = request.get_json(force=True)
    message = str(data.get("message","")).strip()
    if not message:
        return jsonify(error="Bitte eine Nachricht eingeben."), 400
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        return jsonify(reply="Ich bin MISSION, deine redaktionelle Assistenz. Der Chat ist vorbereitet, aber die Sprachmodell-Anbindung ist noch nicht aktiviert. Hinterlege OPENAI_API_KEY als sichere Umgebungsvariable im Hosting, um echte KI-Antworten freizuschalten.\n\nBis dahin kann ich dir die redaktionelle Struktur vorbereiten: Thema, Kategorie, Fakten-/Fiktionsstatus, Quellenprüfung und Veröffentlichungsentwurf.", mode="setup")
    try:
        client = OpenAI(api_key=key)
        response = client.responses.create(
            model=os.getenv("OPENAI_MODEL","gpt-4.1-mini"),
            instructions=SYSTEM,
            input=message
        )
        return jsonify(reply=response.output_text, mode="ai")
    except Exception:
        app.logger.exception("MISSION assistant request failed")
        return jsonify(error="Die KI-Anfrage ist fehlgeschlagen. Bitte Serverprotokoll prüfen; keine Zugangsdaten im Chat teilen."), 502

@app.get("/health")
def health():
    return jsonify(status="ok", service="mission-archiv")

if __name__ == "__main__":
    init_db()
    app.run(host="0.0.0.0", port=int(os.getenv("PORT","8080")))
