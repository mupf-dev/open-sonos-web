---
title: Finding your speakers
summary: How OSW finds the speakers on your home network, what helps when discovery comes up empty, and how it works under WSL2.
group: betrieb
order: 20
quelle: README
de: lautsprecher-finden
---
## Automatic discovery

OSW discovers speakers via SSDP multicast. This only works when the server runs **on the same network** as the speakers. With Docker, the container must use the host network (`network_mode: host`, as in the included `docker-compose.yml`).

## If nothing is found

The interface then shows a connection dialog. There are three ways forward:

1. **Enter the IP address of one speaker.** You find it in the Sonos app under *Settings › System › About my system*. One speaker is enough – all other rooms are found through it.
2. Start the **network scan** in the dialog.
3. Set an **environment variable** at startup, e.g. `SONOS_HOSTS=192.0.2.40`.

## Windows with WSL2

In the default NAT mode, WSL2 does not see multicast traffic from your home network. Two solutions:

- **Enter the IP address** – unicast works in NAT mode too.
- Enable **mirrored networking**: add the following to `%UserProfile%\.wslconfig` and restart WSL.

```ini
[wsl2]
networkingMode=mirrored
```

The repository's `windows/` folder contains PowerShell scripts that apply and revert this setting (with a backup).

## Phones and tablets

Mobile devices must be able to reach the server – so run it on a device on your home network, not only inside a WSL or container environment without network access. The easiest way is Docker on a Raspberry Pi or NAS (see [Installation](installation.html)).
