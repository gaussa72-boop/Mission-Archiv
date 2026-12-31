# MISSION — Mission-Archiv

Ein deutschsprachiges Blog- und Missionsarchiv mit redaktioneller Assistenz.

## Funktionen
- Responsive Website mit Journal, Themenwelten und Chat-Oberfläche.
- Beiträge werden mit Rohfassung und redigierter Fassung in SQLite gespeichert.
- Status startet immer als **Entwurf**; es gibt keine automatische Veröffentlichung.
- MISSION-KI hilft bei Ideen, Struktur, Redaktion und Quellen-/Faktenkennzeichnung.
- Wissenschaftliche Hypothesen, Fiktion und belegbare Tatsachen sollen getrennt bleiben.

## Ate-Rea-Jahresberichte 2026

Die redaktionellen Dokumente liegen im Ordner `docs/` und sind zunächst **interne Prüfentwürfe**, keine automatisch veröffentlichten Blogbeiträge:

- [Gesamtdokumentation des Ate-Rea-Universums](docs/ATE-REA-UNIVERSUM-GESAMTDOKUMENTATION-2026.md)
- [Jahreschronik 2026](docs/JAHRESCHRONIK-2026.md)
- [Heldentatenbericht – Ate-Rea-Vermächtnis-Chronik](docs/HELDENTATENBERICHT-ATE-REA-VERMAECHTNIS.md)
- [Heldentatenbericht – MISSION / Archiv der Ideen](docs/HELDENTATENBERICHT-MISSION-ARCHIV.md)
- [Heldentatenbericht – Meta-Wissenschaftsforum](docs/HELDENTATENBERICHT-META-WISSENSCHAFTSFORUM.md)
- [Heldentatenbericht – CharacterVerse](docs/HELDENTATENBERICHT-CHARACTERVERSE.md)
- [Zentrales Quellen- und Versionsarchiv](docs/ARCHIV-QUELLEN-VERSIONEN-2026.md)

Die Berichte trennen fiktionale Handlungen von realen Projekt- und Softwareereignissen. Unvollständige Quellen und noch offene Prüfungen sind ausdrücklich markiert. Eine Veröffentlichung setzt menschliche Freigabe und einen erfolgreichen Deployment-/Laufzeittest voraus.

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

## Automatische Geschichten (GitHub Actions)

Der Workflow `.github/workflows/daily-stories.yml` erstellt viermal täglich eine neue Ate-Rea-Geschichte und committet Rohfassung und redigierte Fassung getrennt unter `content/raw/` und `content/edited/`. Die geplanten UTC-Läufe entsprechen im Winter 06:00, 12:00, 18:00 und 00:00 Uhr Europe/Berlin; während der Sommerzeit verschiebt sich die lokale Uhrzeit um eine Stunde.

**Einmalige Einrichtung:** In GitHub unter Settings → Secrets and variables → Actions das Repository-Secret `OPENAI_API_KEY` hinzufügen. Ohne dieses Secret bleibt der Workflow aus Sicherheitsgründen ohne KI-Aufruf und bricht mit einer klaren Meldung ab. Veröffentlichungen werden nicht automatisch vorgenommen; neue Texte bleiben Entwürfe.
