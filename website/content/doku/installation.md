---
title: Installation
summary: OSW mit Python oder Docker installieren, Port und Lautsprecher vorgeben, dauerhaft im Heimnetz betreiben und aktualisieren.
group: betrieb
order: 10
quelle: README
---
## Voraussetzungen

- **Python 3.10 oder neuer** – oder **Docker** mit Docker Compose
- ein Gerät im **selben Netz** wie die Lautsprecher, z. B. Raspberry Pi, NAS oder PC. Die automatische Suche nutzt Multicast (SSDP) und funktioniert nur innerhalb des Heimnetzes.
- ein aktueller Browser auf Desktop, Tablet oder Handy

## Mit Python

```sh
git clone https://github.com/mupf-dev/open-sonos-web
cd open-sonos-web
./run.sh
```

Beim ersten Start legt `run.sh` eine virtuelle Umgebung (`.venv`) an und installiert die Abhängigkeiten aus `requirements.txt`. Danach ist die Oberfläche unter `http://localhost:8080` erreichbar.

| Aufruf | Wirkung |
|---|---|
| `./run.sh` | normaler Start auf Port 8080 |
| `./run.sh --port 9000` | anderer Port |
| `./run.sh --demo` | Demomodus mit simulierten Räumen, ohne Lautsprecher |

## Mit Docker

```sh
docker compose up -d --build   # http://<host>:8080
```

Die mitgelieferte `docker-compose.yml` nutzt `network_mode: host`. Das ist nötig, damit die automatische Suche die Multicast-Antworten der Lautsprecher empfängt. So eignet sich Docker gut für den Dauerbetrieb auf Raspberry Pi oder NAS.

## Lautsprecher vorgeben

Findet die Suche nichts, fragt die Oberfläche nach der IP-Adresse **eines** Lautsprechers; alle anderen Räume werden darüber gefunden. Alternativ lässt sich die Adresse beim Start vorgeben:

```sh
SONOS_HOSTS=192.0.2.40 ./run.sh
```

Mehr dazu, auch zu WSL2 unter Windows: [Lautsprecher finden](lautsprecher-finden.html).

## Daten

Lokale Einstellungen, die Tokens verknüpfter Musikdienste und der Cover-Cache liegen im Ordner `data/`. Er wird beim ersten Start angelegt und gehört nicht ins Repository.

## Aktualisieren

```sh
git pull
./run.sh                        # bzw.
docker compose up -d --build
```

## Sicherheit

OSW hat bewusst keine Anmeldung: Wer die Seite im Netz erreicht, kann die Lautsprecher steuern – wie mit der Sonos-App. Den Port daher nicht ins Internet freigeben und nicht über eine Portweiterleitung erreichbar machen.
