# Zentrales Quellen- und Versionsarchiv – Ate Rea 2026

**Archivstand:** 31.12.2026  
**Dokumentversion:** 0.1  
**Freigabestatus:** interne Dokumentation / Entwurf

## 1. Quellenregister

| ID | Quelle | Art | Belegt | Grenze |
|---|---|---|---|---|
| AR-01 | [Ate-Rea-Vermächtnis Startseite](https://github.com/gaussa72-boop/Ate-Rea-Verm-chtnis/blob/main/index.html) | Website-Quelltext | Saga-Grundidee, Figuren-/Werkdarstellung, thematische Einordnung | keine Vollständigkeitsgarantie für Manuskripte |
| AR-02 | [Vier Tageschroniken](https://github.com/gaussa72-boop/Ate-Rea-Verm-chtnis/blob/main/geschichten/index.html) | Chronikindex | vier Tagesbereiche und datierte Kurzbeschreibungen | Index ist keine lückenlose Jahresliste |
| AR-03 | [27.11.2026 – Das Archiv, das noch nicht träumte](https://github.com/gaussa72-boop/Ate-Rea-Verm-chtnis/blob/main/geschichten/2026-11-27-das-archiv-das-noch-nicht-traeumte.html) | Primärgeschichte | Handlung um Nhal-Seren, Mirael und VESPRA-0; Fiktionshinweis | fiktionaler Text, kein realer Ereignisbericht |
| AR-04 | [Ate-Rea Bibliothek](https://github.com/gaussa72-boop/Ate-Rea-Verm-chtnis/blob/main/bibliothek.html) | Website-Quelltext | Werkübersicht, Leseproben- und Zahlungs-/Download-Hinweise | Zahlungsseite prüft laut Quelltext keine Zahlung und gibt keine Dateien automatisch aus |
| AR-05 | [CharacterVerse README](https://github.com/gaussa72-boop/ate-rea-characterverse/blob/main/README.md) | Projektbeschreibung | 11 dokumentierte Figuren, dynamischer Katalog und Avatargrenzen | keine Vollständigkeit gegenüber externen Manuskripten |
| AR-06 | [MISSION README](https://github.com/gaussa72-boop/Mission-Archiv/blob/main/README.md) | Projektbeschreibung | Redaktionsablauf, Entwurfsstatus, Quellenkennzeichnung | noch kein vollständiges öffentliches CMS |
| AR-07 | [MISSION Backend](https://github.com/gaussa72-boop/Mission-Archiv/blob/main/app.py) | Quellcode | Speicherung von Roh-/Redigattext, Quellenstatus, optionaler ULTIMA-Sync | zentrale Synchronisierung nur bei gültiger Konfiguration und erfolgreicher Antwort |
| AR-08 | [Ate-Rea-Projektseite](https://github.com/gaussa72-boop/Ate-Rea-/blob/main/index.html) | Website-Quelltext | Projekt-Einstiegsseite als Grundgerüst | laut Seite noch keine freigegebenen Projektinhalte |

## 2. Versionshistorie dieses Berichtspakets

| Version | Datum | Änderung | Status |
|---|---|---|---|
| 0.1 | 31.12.2026 | Erstfassung: Gesamtdokumentation, Teilchronik, drei blog-/projektbezogene Berichte und Quellenregister erstellt | Entwurf; menschliche Prüfung offen |

GitHub-Commits sind die maßgebliche technische Versionshistorie der Dateien. Jede spätere Änderung muss mit Commit-SHA und Datum ergänzt werden. Dieses Dokument darf nicht nachträglich so geändert werden, dass ein Entwurf wie eine bereits veröffentlichte Fassung erscheint.

## 3. Prüfprotokoll

- [x] Primärquellen und README-Dateien für die hier genannten Projekte geprüft.
- [x] Fiktion und technische Projektfakten getrennt.
- [x] Ungeprüfte oder fehlende Quellen als offen markiert.
- [x] Veröffentlichungsstatus der MISSION-Anwendung aus README und Backend berücksichtigt.
- [x] Render-Status der relevanten Dienste geprüft: aktuell wegen Billing suspendiert.
- [ ] Vollständige Manuskriptinventur für alle Werke.
- [ ] Vollständige Erfassung sämtlicher Chroniken 2026.
- [ ] Einzelprüfung aller Figurenhandlungen gegen Primärkapitel.
- [ ] Ausführung der automatisierten Tests und Speicherung der Testprotokolle.
- [ ] Menschliche redaktionelle Freigabe.
- [ ] Veröffentlichung auf den jeweiligen Blogs nach Freigabe und erfolgreichem Deploy.

## 4. Technischer Deploy-Hinweis

Die geprüften Render-Dienste im betroffenen Workspace sind derzeit billing-suspendiert. Die GitHub-Commits können gespeichert werden; ein Render-Deploy wird dadurch nicht erfolgreich, solange die Sperre besteht. Bei aktiver Abrechnung und freigegebenem Dienst löst ein Push auf den konfigurierten `main`-Branch den Auto-Deploy aus.

**Keine Zugangsdaten, API-Schlüssel oder Tokens gehören in dieses Archiv.**
