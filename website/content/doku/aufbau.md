---
title: Aufbau und REST-API
summary: Wie OSW aufgebaut ist – Server mit FastAPI und SoCo, Oberfläche ohne Build-Schritt, REST-API mit eingebauter Dokumentation, lokale Daten.
group: entwicklung
order: 40
quelle: README
---
## Überblick

OSW besteht aus zwei Teilen, die zusammen ausgeliefert werden:

- einem **Server in Python** (FastAPI), der die Lautsprecher über UPnP mit der Bibliothek [SoCo](https://github.com/SoCo/SoCo) steuert und eine REST-API anbietet,
- einer **Oberfläche** aus schlichtem HTML, CSS und JavaScript – ohne Framework und ohne Build-Schritt.

Die Lautsprecher werden direkt im lokalen Netz angesprochen; es gibt keine Verbindung zur Sonos-Cloud und kein Konto.

## Bausteine

| Pfad | Aufgabe |
|---|---|
| `app/main.py` | REST-API (FastAPI), Dokumentation unter `/api/docs` |
| `app/sonos_service.py` | Steuerung der Lautsprecher über SoCo |
| `app/music_services.py` | Musikdienste (Spotify und andere) über die Sonos-SMAPI |
| `app/media_info.py` | Songtexte, Infos zu den Künstlern und Musikvideos |
| `app/demo_service.py` | simuliertes System für den Demomodus |
| `static/` | Oberfläche (HTML/CSS/JS) |
| `static/i18n/` | Übersetzungen, eine JSON-Datei je Sprache |
| `data/` | lokale Einstellungen, Tokens der Musikdienste, Cover-Cache (wird angelegt, nicht im Repository) |
| `website/` | Quellen dieser Website; die gebaute Seite liegt in `docs/` |

## REST-API

Alles, was die Oberfläche kann, läuft über die REST-API des Servers. Ihre interaktive Dokumentation ist im laufenden Server unter `http://localhost:8080/api/docs` erreichbar. Fehler liefert der Server als Codes, die die Oberfläche übersetzt (Schlüssel `err.*`, siehe [Übersetzen](uebersetzen.html)).

## Musikdienste

Zum Durchstöbern verknüpft sich OSW einmal mit dem Dienst – wie ein zusätzlicher Sonos-Controller – und nutzt dafür die Schnittstelle, über die auch Sonos-Lautsprecher mit Musikdiensten sprechen (SMAPI). Das Token liegt in `data/music_tokens.json`. Die Anmeldung der Lautsprecher bleibt unberührt.

## Bühnenansicht und externe Dienste

`app/media_info.py` holt für die Bühnenansicht zeitsynchrone Songtexte von lrclib.net, Infos zu den Künstlern von wikipedia.org und ein passendes Musikvideo von YouTube (eingebettet über youtube-nocookie.com). Dafür werden Künstler, Titel, Album und Dauer übertragen – nur, solange die Bühnenansicht genutzt wird.

## Demomodus

`./run.sh --demo` ersetzt die echten Lautsprecher durch ein simuliertes System mit vier Räumen, Playlists, Favoriten und Songtexten. Er eignet sich zum Ausprobieren, für Aufnahmen und für die Arbeit an der Oberfläche ohne Lautsprecher.
