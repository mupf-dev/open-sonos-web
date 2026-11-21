# OSW (Open Sonos Web) – Projekt-Website

Quellen und Generator der öffentlichen Website von **OSW (Open Sonos Web)**: <https://mupf-dev.github.io/open-sonos-web/>.

Die Website liegt im Unterordner `website/`, weil `static/` an der Wurzel des Repositorys der App gehört. Gebaut wird nach `../docs/`; GitHub Pages liefert main:/docs aus.

Zweisprachig: **Deutsch** an der Wurzel, **Englisch** unter `en/`. Gestaltung, Generator und Prüfskript
kommen aus dem gemeinsamen Design-Kern **site-kit** (Ordner `kit/`, nicht hier bearbeiten).

## Aufbau

| Pfad | Inhalt |
|---|---|
| `content/seiten/*.md`, `content/en/seiten/*.md` | Hauptseiten DE/EN; englische Seiten nennen ihr deutsches Gegenstück mit `de: <slug>` |
| `content/doku/*.md`, `content/en/doku/*.md` | Dokumentationsseiten (Regeln: `tools/INHALTSREGELN.md`) |
| `static/` | Icon und Bilder (`img/`: Aufnahmen aus dem Demomodus als WebP, `og.png` für Vorschauen) – werden nach `../docs/assets/` kopiert |
| `build.py` | Angaben der Website (Name, Navigation, Texte, Logo, Umbruchstellen der Kopfzeile) |
| `check-leaks.py`, `check-leaks.sh` | Prüfung auf verbotene Inhalte (Muster dieser Website + Kern) |
| `sitekit.json` | Name des Akzent-Themes in site-kit |
| `kit/` | Kopie des Design-Kerns aus site-kit (Generator, Stylesheet, Skript, Theme) |
| `../docs/` | **generierte** Website (eingecheckt, von GitHub Pages aus main:/docs ausgeliefert, wird bei jedem Bauen geleert) |

## Bauen und prüfen

```sh
./check-leaks.sh                       # baut nach ../docs/ und prüft; Exit 1 bei Funden
python3 -m http.server -d ../docs 8000 # lokal ansehen: http://localhost:8000/
```

## Design-Kern aktualisieren

```sh
python3 ../../site-kit/sync.py .       # kit/ auf den Stand von site-kit bringen
./check-leaks.sh                       # neu bauen und prüfen, dann kit/ und ../docs/ zusammen committen
```

## Lizenz

Die App OSW steht unter der MIT-Lizenz (`../LICENSE`). Für diesen Ordner gilt abweichend: Generator, Skripte
und Stylesheet (inkl. `kit/`) unter AGPL-3.0-or-later, Texte und Bilder der Website unter CC BY 4.0 (`LICENSES/`).
