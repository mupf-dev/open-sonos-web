---
title: Architecture and REST API
summary: How OSW is built – a FastAPI and SoCo server, an interface without a build step, a REST API with built-in docs, local data.
group: entwicklung
order: 40
quelle: README
de: aufbau
---
## Overview

OSW consists of two parts that ship together:

- a **Python server** (FastAPI) that controls the speakers via UPnP using the [SoCo](https://github.com/SoCo/SoCo) library and offers a REST API,
- an **interface** in plain HTML, CSS and JavaScript – no framework, no build step.

The speakers are addressed directly on the local network; there is no connection to the Sonos cloud and no account.

## Building blocks

| Path | Purpose |
|---|---|
| `app/main.py` | REST API (FastAPI), docs at `/api/docs` |
| `app/sonos_service.py` | speaker control via SoCo |
| `app/music_services.py` | music services (Spotify and others) via the Sonos SMAPI |
| `app/media_info.py` | lyrics, artist info and music videos |
| `app/demo_service.py` | simulated system for demo mode |
| `static/` | user interface (HTML/CSS/JS) |
| `static/i18n/` | translations, one JSON file per language |
| `data/` | local settings, music service tokens, cover cache (created automatically, not in the repository) |
| `website/` | sources of this website; the built site lives in `docs/` |

## REST API

Everything the interface does goes through the server's REST API. Its interactive documentation is available on the running server at `http://localhost:8080/api/docs`. The server returns errors as codes that the interface translates (keys `err.*`, see [Translating](translating.html)).

## Music services

To browse a service, OSW links itself to it once – like an additional Sonos controller – using the same interface Sonos speakers use to talk to music services (SMAPI). The token is stored in `data/music_tokens.json`. The speakers' own sign-in is not affected.

## Stage view and external services

For the stage view, `app/media_info.py` fetches time-synced lyrics from lrclib.net, artist info from wikipedia.org and a matching music video from YouTube (embedded via youtube-nocookie.com). Artist, title, album and duration are sent for this – only while the stage view is in use.

## Demo mode

`./run.sh --demo` replaces the real speakers with a simulated system with four rooms, playlists, favorites and lyrics. It is handy for trying OSW out, for screenshots and for working on the interface without speakers.
