#!/usr/bin/env python3
"""Kontrollerar att handoff-repot går att läsa i början av ett pass.

Kör: python3 verktyg/kolla.py
Bara standardbiblioteket, Python 3.9 eller senare. Slutkod 1 vid fel.
"""
import re
import sys
from pathlib import Path

REGEL_RADER = 150
LAGE_RADER = 300
LAGE_BYTE = 30_000
LARDOMAR_ANTAL = 40

LANK = re.compile(r"\]\(([^)\s]+)\)")
HEMLIGT = [re.compile(m) for m in (
    r"gh[pousr]_[A-Za-z0-9]{30,}",
    r"github_pat_[A-Za-z0-9_]{30,}",
    r"\bsk-[A-Za-z0-9_-]{30,}",
    r"AKIA[0-9A-Z]{16}",
    r"xox[abpr]-[A-Za-z0-9-]{10,}",
    r"-----BEGIN [A-Z ]*PRIVATE KEY-----",
    r"\b\d{9,10}:[A-Za-z0-9_-]{35}\b",
)]


def trasiga_lankar(rot, fil):
    i_kod = False
    for nr, rad in enumerate(fil.read_text(encoding="utf-8").splitlines(), 1):
        if rad.lstrip().startswith("```"):
            i_kod = not i_kod
            continue
        if i_kod:
            continue
        for mal in LANK.findall(rad):
            if re.match(r"[a-z][a-z0-9+.-]*:", mal) or mal[0] in "#</":
                continue
            if not (fil.parent / mal.split("#", 1)[0]).exists():
                yield f"{fil.relative_to(rot)}:{nr}: länken {mal} pekar på något som inte finns"


def kolla(rot):
    fel = []
    regler, lista = rot / "AGENTS.md", rot / "PROJEKT.md"
    for f in (regler, lista):
        if not f.is_file():
            fel.append(f"{f.name}: saknas")
    if regler.is_file():
        n = len(regler.read_text(encoding="utf-8").splitlines())
        if n > REGEL_RADER:
            fel.append(f"AGENTS.md: {n} rader, taket är {REGEL_RADER}. Ta bort en regel innan du lägger till en.")

    lardomar = rot / "LARDOMAR.md"
    if lardomar.is_file():
        n = len(re.findall(r"^\d+\. ", lardomar.read_text(encoding="utf-8"), re.M))
        if n > LARDOMAR_ANTAL:
            fel.append(f"LARDOMAR.md: {n} poster, taket är {LARDOMAR_ANTAL}. Flytta en till projektets fil eller arkivet.")

    lagen = sorted((rot / "projekt").glob("*/HANDOFF.md"))
    if not lagen:
        fel.append("projekt/: inga lägesfiler hittades")
    for f in lagen:
        text = f.read_text(encoding="utf-8")
        rader, storlek = len(text.splitlines()), len(text.encode("utf-8"))
        if rader > LAGE_RADER or storlek > LAGE_BYTE:
            fel.append(f"{f.relative_to(rot)}: {rader} rader och {storlek} byte, taket är {LAGE_RADER} rader "
                       f"och {LAGE_BYTE} byte. Skriv om läget, historiken finns i git.")

    if lista.is_file():
        text = lista.read_text(encoding="utf-8")
        for d in sorted((rot / "projekt").glob("*/")):
            if not d.name.startswith("_") and f"projekt/{d.name}/" not in text:
                fel.append(f"projekt/{d.name}: står inte i PROJEKT.md")

    for f in sorted(rot.glob("*.md")) + lagen:
        fel.extend(trasiga_lankar(rot, f))
    for f in sorted(rot.glob("*.md")) + sorted((rot / "projekt").glob("*/*.md")):
        if any(m.search(f.read_text(encoding="utf-8", errors="replace")) for m in HEMLIGT):
            fel.append(f"{f.relative_to(rot)}: ser ut att innehålla en hemlighet")
    return fel


if __name__ == "__main__":
    rot = Path(__file__).resolve().parent.parent
    fel = kolla(rot)
    for f in fel:
        print("FEL", f)
    print(f"{len(list((rot / 'projekt').glob('*/HANDOFF.md')))} lägesfiler kontrollerade, {len(fel)} fel")
    sys.exit(bool(fel))
