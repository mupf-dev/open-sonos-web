---
title: Gut zu wissen
summary: Das Kleingedruckte – lokaler Betrieb ohne Anmeldung, externe Dienste der Bühnenansicht, Musikdienste, Sprachen, Lizenz und Marke.
toc: ja
---
## Lokal, ohne Anmeldung {#lokal}

Wer die Seite in deinem Netz erreicht, kann die Lautsprecher steuern – genau wie mit der Sonos-App. **Stell OSW nicht ins Internet.**

## Externe Dienste {#externe-dienste}

Nur in der Bühnenansicht werden Künstler, Titel, Album und Dauer an diese Dienste geschickt:

| Dienst | Wofür |
|---|---|
| lrclib.net | zeitsynchrone Songtexte |
| wikipedia.org | Infos und Foto zu den Künstlern |
| YouTube (eingebettet über youtube-nocookie.com) | stummes Musikvideo |

Fehlende Playlist-Cover werden über einen verknüpften Musikdienst gesucht.

## Musikdienste {#musikdienste}

Zum Durchstöbern verknüpft sich die Oberfläche einmal mit dem Dienst – wie ein zusätzlicher Sonos-Controller. Das Token liegt lokal in `data/music_tokens.json`. Die Anmeldung der Lautsprecher selbst bleibt unberührt.

## Deine Sprache {#sprache}

Deutsch und Englisch sind eingebaut und folgen dem Browser; umschalten lässt sich unter *Räume › Sprache* (je Gerät gespeichert). Eine weitere Sprache ist nur eine JSON-Datei – siehe [Übersetzen](doku/uebersetzen.html).

## Open Source {#open-source}

MIT-lizenziert, ohne Build-Schritt: Python (FastAPI + SoCo) und schlichtes HTML, CSS und JavaScript. Details unter [Mitmachen](mitmachen.html#lizenz).

## Weiter ein Fall für die Sonos-App {#sonos-app}

Lautsprecher einrichten, Firmware-Updates, Trueplay-Einmessung und Sprachassistenten passieren weiterhin dort.

## Marke {#marke}

OSW (Open Sonos Web) ist ein unabhängiges Open-Source-Projekt. Es steht in keiner Verbindung zu Sonos, Inc. und wird von Sonos weder unterstützt noch gesponsert. Sonos ist eine Marke der Sonos, Inc. Die Aufnahmen auf dieser Website entstanden im Demomodus.
