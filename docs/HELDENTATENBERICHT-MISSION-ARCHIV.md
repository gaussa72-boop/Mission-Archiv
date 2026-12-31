# Heldentatenbericht 2026 – MISSION / Archiv der Ideen

**Publikum:** Autorinnen, Projektentwicklerinnen, Leser und Menschen, die Ideen nachvollziehbar dokumentieren möchten  
**Ton:** klar, reflektiert, redaktionell und sachlich  
**Version:** 0.1 – Entwurf  
**Status:** Projektbericht; nicht als öffentlicher Beitrag freigegeben.

## Worum es hier geht

MISSION ist laut eigener Projektbeschreibung ein deutschsprachiges Blog-, Ideen- und Missionsarchiv. Seine Aufgabe ist nicht, jede Idee sofort als fertige Wahrheit auszugeben, sondern Rohgedanken zu bewahren, redaktionell zu bearbeiten und ihren Quellenstatus sichtbar zu halten.

## Die belegbaren Leistungen des Projekts

### 1. Originalgedanke und Redaktion werden getrennt bewahrt

Die Anwendung speichert `raw_text` und `edited_text` als getrennte Felder. Damit bleibt nachvollziehbar, was ursprünglich eingereicht und was später redaktionell bearbeitet wurde.

**Heldentat des Projekts:** Der ursprüngliche Gedanke muss nicht verschwinden, nur weil der Text verbessert wird.

### 2. Neue Beiträge beginnen als Entwurf

Die Datenbank setzt den Status standardmäßig auf „Entwurf“. Die API speichert neue Beiträge als Entwurf und markiert den Quellenstatus zunächst als „Nicht geprüft“.

**Heldentat des Projekts:** Veröffentlichung wird nicht mit bloßem Speichern verwechselt; die Prüfung bleibt ein eigener Schritt.

### 3. Fakten, Hypothesen und Fiktion sollen unterscheidbar bleiben

Die dokumentierte MISSION-Systemanweisung verlangt eine klare Trennung zwischen Fiktion, persönlicher Reflexion, Hypothese und belegbarer Tatsache. Fehlende Quellen sollen als offene Quellenprüfung gekennzeichnet werden.

**Heldentat des Projekts:** Kreativität darf weit reichen, ohne den Anspruch auf Belegbarkeit aufzugeben.

### 4. Zentrale Archivierung ist vorbereitet, aber nicht automatisch garantiert

Das Backend kann bei vorhandener URL und gültigem Token Beiträge an eine ULTIMA-Daten-API übermitteln. Die Synchronisierung ist optional; wenn sie scheitert, bleibt der lokale Entwurf erhalten. Eine erfolgreiche zentrale Synchronisierung darf daher nur für einzelne bestätigte Antworten behauptet werden.

**Heldentat des Projekts:** Ein fehlgeschlagener externer Sync löscht nicht stillschweigend den lokalen Entwurf.

## Grenzen und offene Punkte

- Die README erklärt ausdrücklich, dass MISSION noch kein vollständiges öffentliches CMS mit Benutzerkonten, Rollen und Veröffentlichungsworkflow ist.
- Die SQLite-Datei benötigt für dauerhafte Datenhaltung ein geeignetes persistentes Volume.
- Die öffentliche Veröffentlichung erfolgt nicht automatisch; der aktuelle Prozess verlangt menschliche Prüfung und Freigabe.
- Dieser Bericht belegt die vorhandene technische Struktur, nicht eine bestimmte Zahl tatsächlich gespeicherter oder veröffentlichter Artikel.

## Quellen

- [MISSION README](https://github.com/gaussa72-boop/Mission-Archiv/blob/main/README.md)
- [MISSION Backend – app.py](https://github.com/gaussa72-boop/Mission-Archiv/blob/main/app.py)
- [MISSION Oberfläche – index.html](https://github.com/gaussa72-boop/Mission-Archiv/blob/main/templates/index.html)

## Freigabe

**Entwurf – nicht veröffentlicht.** Vor Veröffentlichung sind Deployment, persistente Datenhaltung, aktuelle Beiträge und alle behaupteten Veröffentlichungsdaten zu prüfen.
