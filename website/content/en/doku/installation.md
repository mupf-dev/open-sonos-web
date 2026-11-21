---
title: Installation
summary: Install OSW with Python or Docker, set the port and speakers, run it permanently on your home network and keep it up to date.
group: betrieb
order: 10
quelle: README
de: installation
---
## Requirements

- **Python 3.10 or later** – or **Docker** with Docker Compose
- a device on the **same network** as your speakers, e.g. a Raspberry Pi, NAS or PC. Automatic discovery uses multicast (SSDP) and only works within your home network.
- a current browser on desktop, tablet or phone

## With Python

```sh
git clone https://github.com/mupf-dev/open-sonos-web
cd open-sonos-web
./run.sh
```

On first start, `run.sh` creates a virtual environment (`.venv`) and installs the dependencies from `requirements.txt`. The interface is then available at `http://localhost:8080`.

| Command | Effect |
|---|---|
| `./run.sh` | normal start on port 8080 |
| `./run.sh --port 9000` | different port |
| `./run.sh --demo` | demo mode with simulated rooms, no speakers needed |

## With Docker

```sh
docker compose up -d --build   # http://<host>:8080
```

The included `docker-compose.yml` uses `network_mode: host`. This is required so that automatic discovery receives the speakers' multicast replies. That makes Docker a good fit for running permanently on a Raspberry Pi or NAS.

## Setting the speakers

If discovery finds nothing, the interface asks for the IP address of **one** speaker; all other rooms are found through it. Alternatively, set the address at startup:

```sh
SONOS_HOSTS=192.0.2.40 ./run.sh
```

More on this, including WSL2 on Windows: [Finding your speakers](finding-speakers.html).

## Data

Local settings, the tokens of linked music services and the cover cache are stored in the `data/` folder. It is created on first start and does not belong in the repository.

## Updating

```sh
git pull
./run.sh                        # or
docker compose up -d --build
```

## Security

OSW deliberately has no login: anyone who can reach the page on your network can control the speakers – just like with the Sonos app. Do not expose the port to the internet or make it reachable via port forwarding.
