---
title: Mitmachen
summary: Fehler melden, eine Sprache beisteuern, Code verbessern – dazu Lizenz und das Melden von Sicherheitslücken.
toc: ja
---
## Mitmachen {#mitmachen}

Fehler und Vorschläge bitte als Issue im [Repository](https://github.com/mupf-dev/open-sonos-web). Pull Requests sind willkommen – OSW kommt ohne Build-Schritt aus: Server in Python (`app/`), Oberfläche in schlichtem HTML, CSS und JavaScript (`static/`). Zum Ausprobieren ohne Lautsprecher gibt es den Demomodus (`./run.sh --demo`).

## Eine Sprache beisteuern {#sprache}

Die Oberfläche ist vollständig übersetzbar; jede Sprache ist eine einzige JSON-Datei unter `static/i18n/`. Wie das geht und worauf zu achten ist (Platzhalter, Pluralformen, fehlende Schlüssel finden), steht unter [Übersetzen](doku/uebersetzen.html). Pull Requests mit neuen Sprachen sind ausdrücklich willkommen.

## Lizenz {#lizenz}

- **OSW** (Server und Oberfläche) steht unter der [MIT-Lizenz](https://github.com/mupf-dev/open-sonos-web/blob/main/LICENSE).
- Die **Texte dieser Website** stehen unter CC BY 4.0, ihr Generator (Ordner `website/` im Repository) unter AGPL-3.0-or-later.
- Eingesetzte Bibliotheken: unter anderem [SoCo](https://github.com/SoCo/SoCo) und [FastAPI](https://fastapi.tiangolo.com).

## Sicherheitslücke melden {#sicherheit}

Bitte nicht öffentlich als Issue, sondern über die private Meldefunktion des Repositorys (*Security › Report a vulnerability*). Bedenke: OSW ist für das Heimnetz gedacht und hat bewusst keine Anmeldung – siehe [Gut zu wissen](hinweise.html#lokal).
