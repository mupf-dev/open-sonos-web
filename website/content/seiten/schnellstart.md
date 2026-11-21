---
title: Schnellstart
summary: OSW in zwei Minuten starten – mit Python oder Docker, mit echten Lautsprechern oder im Demomodus.
toc: ja
---
OSW läuft überall, wo Python 3.10+ oder Docker läuft – am besten auf einem Gerät im **selben Netz** wie die Lautsprecher (Raspberry Pi, NAS, PC).

## 1. Herunterladen {#herunterladen}

```sh
git clone https://github.com/mupf-dev/open-sonos-web
cd open-sonos-web
```

## 2. Starten {#starten}

Mit Python – beim ersten Start legt `run.sh` selbst eine virtuelle Umgebung (`.venv`) an:

```sh
./run.sh              # http://localhost:8080
./run.sh --port 9000  # anderer Port
```

Oder mit Docker, etwa auf einem Raspberry Pi oder NAS:

```sh
docker compose up -d --build   # http://<host>:8080
```

## 3. Öffnen {#oeffnen}

`http://localhost:8080` im Browser öffnen. OSW sucht die Lautsprecher selbst. Findet es nichts, erscheint ein Dialog: Dort die IP-Adresse **eines** Lautsprechers eingeben (Sonos-App › Einstellungen › System › Über mein System) – alle anderen Räume werden darüber gefunden. Mehr dazu unter [Lautsprecher finden](doku/lautsprecher-finden.html).

## Nur umsehen: Demomodus {#demo}

```sh
./run.sh --demo
```

Startet ein simuliertes System mit vier Räumen – ganz ohne Lautsprecher. Genau so sind die Aufnahmen auf dieser Website entstanden.

## Vom Handy oder Tablet aus {#mobil}

Damit die Oberfläche auch auf Handy oder Tablet erreichbar ist, läuft der Server am besten dauerhaft auf einem Gerät im Heimnetz (z. B. per Docker). Ins Internet gehört er nicht – siehe [Gut zu wissen](hinweise.html#lokal).

## Weiter {#weiter}

- [Installation im Detail](doku/installation.html)
- [Lautsprecher finden, auch unter WSL2](doku/lautsprecher-finden.html)
- [Aufbau und REST-API](doku/aufbau.html)
