---
title: Contribute
summary: Report bugs, add a language, improve the code – plus license and how to report a vulnerability.
toc: ja
de: mitmachen
---
## Contribute {#contribute}

Please file bugs and suggestions as issues in the [repository](https://github.com/mupf-dev/open-sonos-web). Pull requests are welcome – OSW has no build step: a Python server (`app/`) and an interface in plain HTML, CSS and JavaScript (`static/`). Demo mode (`./run.sh --demo`) lets you work without speakers.

## Add a language {#language}

The interface is fully translatable; every language is a single JSON file under `static/i18n/`. How it works and what to watch out for (placeholders, plurals, finding missing keys) is described under [Translating](docs/translating.html). Pull requests with new languages are very welcome.

## License {#license}

- **OSW** (server and interface) is released under the [MIT License](https://github.com/mupf-dev/open-sonos-web/blob/main/LICENSE).
- The **texts of this website** are licensed under CC BY 4.0, its generator (folder `website/` in the repository) under AGPL-3.0-or-later.
- Libraries used include [SoCo](https://github.com/SoCo/SoCo) and [FastAPI](https://fastapi.tiangolo.com).

## Report a vulnerability {#security}

Please do not open a public issue; use the repository's private reporting instead (*Security › Report a vulnerability*). Keep in mind: OSW is meant for your home network and deliberately has no login – see [Good to know](fine-print.html#local).
