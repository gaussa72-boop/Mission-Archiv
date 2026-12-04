# MISSION — Mission-Archiv

Ein deutschsprachiges Blog- und Missionsarchiv mit redaktioneller Assistenz.

## Funktionen
- Responsive Website mit Journal, Themenwelten und Chat-Oberfläche.
- Beiträge werden mit Rohfassung und redigierter Fassung in SQLite gespeichert.
- Status startet immer als **Entwurf**; es gibt keine automatische Veröffentlichung.
- MISSION-KI hilft bei Ideen, Struktur, Redaktion und Quellen-/Faktenkennzeichnung.
- Wissenschaftliche Hypothesen, Fiktion und belegbare Tatsachen sollen getrennt bleiben.

## Lokal starten
```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```
Danach http://localhost:8080 öffnen.

## KI aktivieren
Im Hosting als sichere Umgebungsvariablen setzen:
- `OPENAI_API_KEY` — API-Schlüssel, niemals in den Quellcode schreiben.
- `OPENAI_MODEL` — optional; Standard `gpt-4.1-mini`.

Ohne Schlüssel zeigt die Chat-Oberfläche einen Setup-Hinweis und gibt keine vorgetäuschten KI-Antworten aus.

## Hosting
Start command: `gunicorn app:app`
Health check: `/health`
Port: wird über `PORT` gelesen.
Persistente SQLite-Daten benötigen ein dauerhaftes Volume; ohne Volume können Daten bei Neustarts/Deployments verloren gehen.

## Redaktioneller Ablauf
1. Rohfassung unverändert sichern.
2. Redigierte Fassung getrennt speichern.
3. Kategorie und Quellenstatus ergänzen.
4. Fakten, Hypothesen und Fiktion prüfen.
5. Erst nach menschlicher Freigabe veröffentlichen.

Aktuell ist dies ein Archiv- und Entwurfswerkzeug, kein fertiges öffentliches CMS mit Benutzerkonten, Rollen oder Veröffentlichungsworkflow.
