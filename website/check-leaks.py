#!/usr/bin/env python3
# SPDX-FileCopyrightText: 2026 OSW (Open Sonos Web) contributors
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Prüft die generierte Website (und die Quellen) auf verbotene Inhalte – Muster dieser Website.

Die Prüflogik und die gemeinsamen Muster stehen im Kern site-kit (kit/leakcheck.py).
Endet mit Code 1, wenn etwas gefunden wird. Nur Standardbibliothek.

Aufruf:  python3 check-leaks.py [VERZEICHNIS ...]   (Standard: ../docs content – siehe check-leaks.sh)
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / "kit"))
import leakcheck as lc  # noqa: E402  (Kopie aus site-kit, siehe kit/README.md)

lc.PATTERNS += [
    ("Ticketschlüssel", re.compile(r"\b(GP|OSW)-\d+", re.I)),  # Schlüssel des Projekts im internen Projektmanagement
]
# Rust-Projekte: lc.PATTERNS += lc.RUST_PATTERNS

lc.ALLOW_LINES += [
    # öffentliche Adressen des Projekts (Repository und diese Website); sonst bleibt der Accountname verboten
    re.compile(r"github\.com/mupf-dev/open-sonos-web\b"),
    re.compile(r"mupf-dev\.github\.io/open-sonos-web/"),
]

if __name__ == "__main__":
    sys.exit(lc.run(ROOT, sys.argv[1:]))
