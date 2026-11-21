---
title: Übersetzen
summary: Eine neue Sprache für OSW anlegen – eine JSON-Datei, Regeln für Platzhalter, Pluralformen und Listen, fehlende Schlüssel finden.
group: entwicklung
order: 30
quelle: TRANSLATING.md
---
Die Oberfläche ist vollständig übersetzbar. Englisch ist die Hauptsprache und die Referenz; jede weitere Sprache ist eine einzige JSON-Datei.

## Neue Sprache anlegen

1. `static/i18n/en.json` nach `static/i18n/<code>.json` kopieren, mit dem zweibuchstabigen Sprachcode nach ISO 639-1 – z. B. `fr.json`, `es.json`, `nl.json`.
2. Den Anzeigenamen in `_meta` setzen, in der Sprache selbst geschrieben, z. B. `"_meta": { "name": "Français" }`.
3. Die Werte übersetzen. **Die Schlüssel nicht ändern.**
4. Seite neu laden. Die neue Sprache erscheint automatisch unter *Räume › Sprache* – ohne Codeänderung, ohne Build-Schritt, ohne Neustart des Servers.

Die Oberfläche wählt automatisch die Sprache des Browsers, wenn es eine passende Datei gibt, sonst Englisch. Die Wahl unter *Räume › Sprache* wird je Gerät gespeichert.

## Regeln

- **Platzhalter** in geschweiften Klammern werden zur Laufzeit gefüllt und bleiben unverändert: aus `"Volume {name}"` wird z. B. `"Lautstärke {name}"`. Innerhalb des Satzes dürfen sie wandern.
- **Pluralformen** sind Objekte mit den Kategorien von `Intl.PluralRules` für die jeweilige Sprache (`zero`, `one`, `two`, `few`, `many`, `other`); `other` ist Pflicht, z. B. `{ "one": "{count} Titel", "other": "{count} Titel" }`.
- **Listen** wie `days.short` behalten Länge und Reihenfolge (Sonntag zuerst).
- Einige Werte enthalten einfaches HTML (`<b>`, `<i>`, `<br>`, `<code>`) – die Tags bleiben erhalten.
- Fehlende Schlüssel fallen auf Englisch zurück; eine Teilübersetzung funktioniert also schon.

## Prüfen

In der Browser-Konsole, während die Oberfläche in der eigenen Sprache läuft:

| Ausdruck | Zeigt |
|---|---|
| `I18N.untranslated` | Schlüssel, die in der eigenen Datei noch fehlen (stattdessen wurde Englisch gezeigt) |
| `I18N.missing` | Schlüssel, die es nirgends gibt – bitte als Fehler melden |

Jeder fehlende Schlüssel wird beim Durchklicken außerdem einmal in der Konsole gemeldet.

## Hinweise

- Fehlermeldungen des Servers kommen als Codes und werden über die Schlüssel `err.*` übersetzt.
- Inhalte des Demomodus (Raumnamen, Playlists, Songtexte) sind Beispieldaten und bleiben Englisch.
- Pull Requests mit neuen Sprachen sind willkommen – siehe [Mitmachen](../mitmachen.html#sprache).
