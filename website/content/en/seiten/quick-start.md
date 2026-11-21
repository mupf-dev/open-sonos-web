---
title: Quick start
summary: Get OSW running in two minutes – with Python or Docker, with real speakers or in demo mode.
toc: ja
de: schnellstart
---
OSW runs wherever Python 3.10+ or Docker runs – ideally on a device on the **same network** as your speakers (Raspberry Pi, NAS, PC).

## 1. Download {#download}

```sh
git clone https://github.com/mupf-dev/open-sonos-web
cd open-sonos-web
```

## 2. Start {#start}

With Python – on first start, `run.sh` creates its own virtual environment (`.venv`):

```sh
./run.sh              # http://localhost:8080
./run.sh --port 9000  # different port
```

Or with Docker, e.g. on a Raspberry Pi or NAS:

```sh
docker compose up -d --build   # http://<host>:8080
```

## 3. Open {#open}

Open `http://localhost:8080` in your browser. OSW finds your speakers by itself. If it finds nothing, a dialog appears: enter the IP address of **one** speaker (Sonos app › Settings › System › About my system) – all other rooms are found through it. More under [Finding your speakers](docs/finding-speakers.html).

## Just looking: demo mode {#demo}

```sh
./run.sh --demo
```

Starts a simulated system with four rooms – no speakers needed. That is how the screenshots on this website were made.

## From a phone or tablet {#mobile}

To use the interface from a phone or tablet, run the server permanently on a device on your home network (e.g. via Docker). Do not expose it to the internet – see [Good to know](fine-print.html#local).

## Next {#next}

- [Installation in detail](docs/installation.html)
- [Finding your speakers, including WSL2](docs/finding-speakers.html)
- [Architecture and REST API](docs/architecture.html)
