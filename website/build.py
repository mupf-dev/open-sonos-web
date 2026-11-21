#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 OSW (Open Sonos Web) contributors
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Website von OSW (Open Sonos Web) – Angaben der Website; der Generator ist der gemeinsame Kern site-kit (kit/sitekit.py).

Aufruf:  python3 build.py            # baut nach ../docs/ (Pages liefert main:/docs aus)
         python3 build.py --out DIR  # anderes Zielverzeichnis
Aufbau der Inhalte, Kopffelder und Prüfungen: README.md und tools/INHALTSREGELN.md.
"""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "kit"))
import sitekit  # noqa: E402  (Kopie aus site-kit, siehe kit/README.md)

SITE_NAME = "OSW"
SITE_SHORT = "Open Sonos Web"
# Öffentliche Adresse (nur für Open-Graph-Angaben; alle Links der Seiten bleiben relativ)
SITE_URL = "https://mupf-dev.github.io/open-sonos-web/"
REPO_URL = "https://github.com/mupf-dev/open-sonos-web"
# Pfad der Website auf dem Server (nur für die 404-Seite, die GitHub Pages unter beliebigen Pfaden ausliefert).
BASE_PATH = "/open-sonos-web/"

LANGS = {
    "de": {
        "dir": "",
        "docs": "doku",
        "search": "suche.html",
        "index_json": "suche-index.json",
        "nav": [
            ("index.html", "Start"),
            ("funktionen.html", "Funktionen"),
            ("oberflaeche.html", "Oberfläche"),
            ("schnellstart.html", "Schnellstart"),
            ("doku/index.html", "Doku"),
            ("hinweise.html", "Gut zu wissen"),
            ("mitmachen.html", "Mitmachen"),
        ],
        "groups": [("betrieb", "Einrichten und betreiben"), ("entwicklung", "Aufbau und Mitarbeit")],
        "t": {
            "skip": "Zum Inhalt springen", "menu": "Menü", "mainnav": "Hauptnavigation",
            "search": "Suche", "search_ph": "Suchen …", "home_label": "Startseite",
            "toc_label": "Inhalt dieser Seite", "toc_title": "Auf dieser Seite",
            "anchor": "Link zu diesem Abschnitt", "crumbs": "Brotkrumen", "start": "Start",
            "docs": "Dokumentation", "pager": "Weitere Seiten", "source": "Aufbereitet aus",
            "switch": "English", "switch_short": "EN", "switch_label": "English version of this page",
            "tagline": "Schlichte, quelloffene Weboberfläche für Sonos-Lautsprecher – lokal, ohne Cloud und ohne Konto.",
            "og_title": "OSW – Open Sonos Web",
            "foot_license": 'Software unter MIT-Lizenz, Texte dieser Website unter <a href="https://creativecommons.org/licenses/by/4.0/deed.de" rel="license noopener">CC BY 4.0</a>. Unabhängiges Projekt, nicht mit Sonos, Inc. verbunden; Sonos ist eine Marke der Sonos, Inc. Keine Cookies, kein Tracking, keine externen Ressourcen.',
            "foot_links": [("mitmachen.html#lizenz", "Lizenz"), ("mitmachen.html#sicherheit", "Sicherheitslücke melden"), (REPO_URL, "Quellcode"),
                           ("suche.html", "Suche"), ("impressum.html", "Impressum"), ("datenschutz.html", "Datenschutz")],
            "foot_nav": "Rechtliches und Service",
            "prefix_note": "",
            "docs_lead": "Einrichtung, Betrieb und Aufbau von OSW – aufbereitet aus README und TRANSLATING.md des Repositorys.",
            "docs_desc": "Installation, Lautsprechersuche, Übersetzen und Aufbau von OSW (Open Sonos Web).",
            "docs_index_s": "Übersicht aller Doku-Seiten",
            "pages": "Seiten",
            "search_label": "Suchbegriff", "search_btn": "Suchen", "search_desc": "Volltextsuche",
            "search_noscript": 'Die Suche benötigt JavaScript. Alternativ: <a href="doku/index.html">Dokumentationsübersicht</a>.',
            "nf_title": "Seite nicht gefunden",
        },
    },
    "en": {
        "dir": "en/",
        "docs": "docs",
        "search": "search.html",
        "index_json": "search-index.json",
        "nav": [
            ("index.html", "Home"),
            ("features.html", "Features"),
            ("interface.html", "Interface"),
            ("quick-start.html", "Quick start"),
            ("docs/index.html", "Docs"),
            ("fine-print.html", "Good to know"),
            ("contribute.html", "Contribute"),
        ],
        "groups": [("betrieb", "Setup and operation"), ("entwicklung", "Architecture and contributing")],
        "t": {
            "skip": "Skip to content", "menu": "Menu", "mainnav": "Main navigation",
            "search": "Search", "search_ph": "Search …", "home_label": "Home",
            "toc_label": "Contents of this page", "toc_title": "On this page",
            "anchor": "Link to this section", "crumbs": "Breadcrumb", "start": "Home",
            "docs": "Docs", "pager": "More pages", "source": "Adapted from",
            "switch": "Deutsch", "switch_short": "DE", "switch_label": "Deutsche Fassung dieser Seite",
            "tagline": "A clean, open-source web interface for Sonos speakers – local, no cloud, no account.",
            "og_title": "OSW – Open Sonos Web",
            "foot_license": 'Software under the MIT License, website texts under <a href="https://creativecommons.org/licenses/by/4.0/deed.en" rel="license noopener">CC BY 4.0</a>. Independent project, not affiliated with Sonos, Inc.; Sonos is a trademark of Sonos, Inc. No cookies, no tracking, no third-party resources.',
            "foot_links": [("contribute.html#license", "License"), ("contribute.html#security", "Report a vulnerability"), (REPO_URL, "Source code"),
                           ("search.html", "Search"), ("legal-notice.html", "Legal notice"), ("privacy.html", "Privacy policy")],
            "foot_nav": "Legal and service",
            "prefix_note": "",
            "docs_lead": "Setting up, running and understanding OSW – condensed from the repository's README and TRANSLATING.md.",
            "docs_desc": "Installation, speaker discovery, translating and architecture of OSW (Open Sonos Web).",
            "docs_index_s": "Overview of all documentation pages",
            "pages": "Pages",
            "search_label": "Search term", "search_btn": "Search", "search_desc": "Full-text search",
            "search_noscript": 'Search needs JavaScript. Alternatively, browse the <a href="docs/index.html">documentation overview</a>.',
            "nf_title": "Page not found",
        },
    },
}

# Logo (Inline-SVG, 32×32) wie in der App: Ring auf Akzentfläche (logo-bg Fläche, logo-cloud Kontur)
LOGO_SVG = (
    '<svg class="logo" viewBox="0 0 32 32" width="28" height="28" aria-hidden="true" focusable="false">'
    '<rect width="32" height="32" rx="8" class="logo-bg"/>'
    '<circle cx="16" cy="16" r="7" class="logo-cloud" stroke-width="3"/></svg>'
)

# Umbruchstellen der Kopfzeile (px): kompakt, enger, Menü-Schalter – abhängig von der Länge der Navigation.
# Werte so wählen, dass die Kopfzeile bis zur dritten Stelle einzeilig bleibt (im Browser schmaler ziehen).
NAV_BREAKPOINTS = (1180, 1060, 1000)

sitekit.configure(
    root=ROOT, site_name=SITE_NAME, site_short=SITE_SHORT, base_path=BASE_PATH,
    stage="", site_url=SITE_URL, og_image="assets/img/og.png",
    nav_breakpoints=NAV_BREAKPOINTS, langs=LANGS, logo_svg=LOGO_SVG,
)

if __name__ == "__main__":
    # Die Website liegt im Unterordner website/ (static/ der Wurzel gehört der App); Ausgabe nach ../docs
    sys.exit(sitekit.run(["--out", str(ROOT.parent / "docs"), *sys.argv[1:]]))
