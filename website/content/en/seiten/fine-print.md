---
title: Good to know
summary: The fine print – local use without sign-in, external services of the stage view, music services, languages, license and trademark.
toc: ja
de: hinweise
---
## Local, no login {#local}

Anyone who can reach the page on your network can control the speakers – just like with the Sonos app. **Do not expose OSW to the internet.**

## External services {#external-services}

Only the stage view sends artist, title, album and duration to these services:

| Service | Used for |
|---|---|
| lrclib.net | time-synced lyrics |
| wikipedia.org | artist info and photo |
| YouTube (embedded via youtube-nocookie.com) | muted music video |

Missing playlist covers are looked up via a linked music service.

## Music services {#music-services}

To browse a service, the interface links itself to it once – like an additional Sonos controller. The token is stored locally in `data/music_tokens.json`. Your speakers' own sign-in stays untouched.

## Your language {#language}

English and German are built in and follow your browser; switch under *Rooms › Language* (stored per device). Another language is just one JSON file – see [Translating](docs/translating.html).

## Open source {#open-source}

MIT-licensed, no build step: Python (FastAPI + SoCo) and plain HTML, CSS and JavaScript. Details under [Contribute](contribute.html#license).

## Still a job for the Sonos app {#sonos-app}

Setting up speakers, firmware updates, Trueplay tuning and voice assistants still happen there.

## Trademark {#trademark}

OSW (Open Sonos Web) is an independent open-source project. It is not affiliated with, endorsed or sponsored by Sonos, Inc. Sonos is a trademark of Sonos, Inc. The screenshots on this website were taken in demo mode.
