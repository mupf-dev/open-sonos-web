---
title: Lautsprecher finden
summary: Wie OSW die Lautsprecher im Heimnetz findet, was hilft, wenn die Suche leer bleibt, und wie es unter WSL2 funktioniert.
group: betrieb
order: 20
quelle: README
---
## Automatische Suche

OSW sucht die Lautsprecher per SSDP-Multicast. Das klappt nur, wenn der Server **im selben Netz** läuft wie die Lautsprecher. Unter Docker muss der Container dafür im Host-Netz laufen (`network_mode: host`, so in der mitgelieferten `docker-compose.yml`).

## Wenn nichts gefunden wird

Die Oberfläche zeigt dann einen Verbindungsdialog. Es gibt drei Wege:

1. **IP-Adresse eines Lautsprechers eingeben.** Sie steht in der Sonos-App unter *Einstellungen › System › Über mein System*. Ein Lautsprecher genügt – alle anderen Räume werden über ihn gefunden.
2. **Netzwerk-Scan** im Dialog starten.
3. **Umgebungsvariable** beim Start setzen, z. B. `SONOS_HOSTS=192.0.2.40`.

## Windows mit WSL2

Im voreingestellten NAT-Modus sieht WSL2 keinen Multicast-Verkehr aus dem Heimnetz. Zwei Lösungen:

- **IP-Adresse eingeben** – Unicast funktioniert auch im NAT-Modus.
- **Gespiegeltes Netz** einschalten: in `%UserProfile%\.wslconfig` eintragen und WSL neu starten.

```ini
[wsl2]
networkingMode=mirrored
```

Im Ordner `windows/` des Repositorys liegen PowerShell-Skripte, die diese Einstellung setzen und wieder zurücknehmen (mit Sicherungskopie).

## Handy und Tablet

Der Server muss für mobile Geräte erreichbar sein – also auf einem Gerät im Heimnetz laufen, nicht nur in einer WSL- oder Container-Umgebung ohne Netzfreigabe. Am einfachsten ist Docker auf Raspberry Pi oder NAS (siehe [Installation](installation.html)).
