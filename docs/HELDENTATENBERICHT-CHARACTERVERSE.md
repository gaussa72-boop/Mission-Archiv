# Heldentatenbericht 2026 – Ate-Rea CharacterVerse

**Publikum:** Leser fiktionaler Figurenwelten, Rollenspiel- und Avatar-Nutzer  
**Ton:** charakterorientiert, zugänglich, mit klarer Trennung von Lore und Softwarestatus  
**Version:** 0.1 – Entwurf  
**Status:** Projektbericht; nicht als öffentlicher Beitrag freigegeben.

## Das Jahr in einem Satz

Das CharacterVerse hat seine dokumentierte Figurenbasis erweitert und die Galerie technisch so ausgerichtet, dass Figurenkatalog und auswählbare Rollen dieselben IDs verwenden.

## Die belegbaren Projektleistungen

### 1. Ein gemeinsamer Figurenkatalog

Die README dokumentiert elf Hauptfiguren: sechs ursprüngliche Kernfiguren und fünf zusätzliche Protagonisten der Chroniken aus November und Dezember 2026 – Kaelor, Talaris, Elya Var, Ilyra und Teren neben Ate Rea, AIte, Ionos, Shea, Aleron und Urlichta.

**Heldentat des Projekts:** Die Figuren werden in einem gemeinsamen Katalog verwaltet, statt Galerie und Chatprofile auseinanderlaufen zu lassen.

### 2. Die Galerie lädt den Katalog dynamisch

Die Galerie nutzt den Server-Endpunkt `/api/characters`. Dadurch beziehen auswählbare Avatare und Chatprofile ihre IDs aus derselben Quelle.

**Heldentat des Projekts:** Eine zentrale Datenquelle verringert widersprüchliche Figurenlisten.

### 3. Figuren werden visuell unterscheidbar

Die 3D-Szene nutzt für die Katalog-IDs unterschiedliche Farbpaletten. Die README stellt ausdrücklich klar, dass es sich um stilisierte gemeinsame 3D-Avatarformen handelt, nicht um elf individuell modellierte oder fotorealistische Figuren.

**Heldentat des Projekts:** Die visuelle Auswahl wird erweitert, ohne den technischen Entwicklungsstand zu übertreiben.

### 4. Testgrundlage ergänzt

Das Repository enthält ein `npm test`-Skript zur Prüfung des Katalogs und der Galerieintegration sowie einen GitHub-Actions-Workflow für Push- und Pull-Request-Prüfungen. Die Existenz des Tests und Workflows ist nicht dasselbe wie ein erfolgreich protokollierter Testlauf. Für diesen Bericht wird kein nicht nachgewiesenes Testergebnis behauptet.

## Figurenlore: Grenzen der Aussage

Die elf Namen sind als dokumentierter Katalog belegt. Dieser Bericht schreibt einzelnen Figuren keine zusätzlichen Abenteuer, Siege oder Eigenschaften zu, wenn diese nicht aus einer geprüften Primärchronik hervorgehen. Die individuellen Heldentaten der Figuren müssen anhand ihrer jeweiligen Originalkapitel ergänzt werden.

## Quellen

- [CharacterVerse README](https://github.com/gaussa72-boop/ate-rea-characterverse/blob/main/README.md)
- [CharacterVerse jüngster Katalog-Commit](https://github.com/gaussa72-boop/ate-rea-characterverse/commit/277a365817c42309b5f2ae7910231d05df051d33)

## Freigabe

**Entwurf – nicht veröffentlicht.** Der Code- und Teststatus muss nach Wiederherstellung des Render-Dienstes und Ausführung der Tests erneut geprüft werden.
