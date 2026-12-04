# MISSION – zentrale Archivierungsregeln

Stand: 2026-12-04

Dieses Manifest definiert die redaktionelle Ablage für neue Inhalte. Es ist eine Routing- und Arbeitsgrundlage, noch keine automatische ChatGPT-zu-GitHub-Synchronisation.

## Verifizierte Ziel-Repositories

| Themenbereich | Repository | GitHub-Konto | Status |
|---|---|---|---|
| Zentrales Missionsarchiv | gaussa72-boop/Mission-Archiv | gaussa72-boop | erreichbar, Schreibzugriff |
| Ate-Rea-Vermächtnis | gaussa72-boop/Ate-Rea-Verm-chtnis | gaussa72-boop | erreichbar, Schreibzugriff |
| Ate-Rea CharacterVerse | gaussa72-boop/ate-rea-characterverse | gaussa72-boop | erreichbar, Schreibzugriff |
| Quantenformel | gaussa72-boop/Quantenformel | gaussa72-boop | erreichbar, Schreibzugriff |
| Neuroforge / Technologisierte Einheit – technische KI-Inhalte | gaussa72-boop/Neuroforge | gaussa72-boop | erreichbar, Schreibzugriff |
| Ate-Rea-Chronik | ariandomimate-blip/Ate-Rea-Verm-chtnis-chronik | ariandomimate-blip | erreichbar, Schreibzugriff |

## Ablageprinzip

Jeder Beitrag wird als eigenständige, datierte Markdown-Datei abgelegt:
- `content/raw/YYYY/MM/YYYY-MM-DD-slug.md` – unveränderte Rohfassung
- `content/edited/YYYY/MM/YYYY-MM-DD-slug.md` – redigierte Fassung
- `content/index.md` – chronologischer Verweis auf vorhandene Beiträge

Pflichtmetadaten: Titel, Datum, Zielblog, Kategorie, Tags, Genre/Status (Fiktion, Reflexion, Hypothese oder belegbare Tatsache), Quellenstatus und Veröffentlichungsstatus.

## Redaktionelle Regeln

1. Rohfassung niemals überschreiben.
2. Redigierte Fassung getrennt speichern.
3. Nichts automatisch öffentlich veröffentlichen; Status startet als Entwurf.
4. Keine unbelegten Tatsachenbehauptungen. Fehlende Prüfung als „Quellenprüfung offen“ kennzeichnen.
5. Wissenschaftliche Spekulation klar von etablierter Forschung trennen.
6. Keine Duplikate anlegen; bestehende Einträge und Archive erhalten.
7. Veröffentlichungsstatus erst nach erfolgreicher Prüfung des tatsächlichen Deployments auf „live“ setzen.
8. Vor jedem Commit Ziel-Repository, Branch und Schreibberechtigung prüfen.

## Grenzen der aktuellen Einrichtung

Dieses Manifest und die Repository-Hinweise dokumentieren die vereinbarte Struktur. Sie übertragen nicht automatisch Nachrichten aus einem Chat in GitHub. Eine echte Ende-zu-Ende-Automatik benötigt eine autorisierte Anwendung/Backend-Verbindung mit sicher hinterlegtem GitHub-Token, eine Freigabeoberfläche und Tests. Tokens niemals in Dateien oder Chatnachrichten ablegen.

## Nicht automatisch einbeziehen

Shop-/Commerce-Repositories und ausdrücklich ausgenommene Projekte werden nicht als redaktionelle Blogs behandelt, insbesondere Aktiv-Lyca, Webshop.Parfum, sneaker, rothshild-order und Bullrun.Apparel.
