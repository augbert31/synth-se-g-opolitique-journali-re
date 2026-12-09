#!/usr/bin/env python3
"""Lit les articles libres d'accès du jour et extrait leur texte pour la synthèse.

Usage :
    .venv/Scripts/python scripts/lire_articles.py URL1 URL2 ...

Récupère chaque page, en extrait les paragraphes (via feedparser.bs4 si
disponible, repli sur regex) et écrit le résultat dans
syntheses/_sources_du_jour.txt. Un article payant ou inaccessible est
signalé explicitement (aucun contournement de paywall).
"""

from __future__ import annotations

import argparse
import re
import ssl
import sys
import urllib.request
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
SORTIE_DEFAUT = RACINE / "syntheses" / "_sources_du_jour.txt"
USER_AGENT = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
              "(KHTML, like Gecko) Chrome/131.0 Safari/537.36")
TIMEOUT_S = 25


def extraire_paragraphes(html: str) -> list[str]:
    """Extraits les <p> via BeautifulSoup, avec repli regex en son absence."""
    try:
        from bs4 import BeautifulSoup  # noqa: PLC0415 — optionnel (venv)

        soup = BeautifulSoup(html, "html.parser")
        for tag in soup(["script", "style", "nav", "header", "footer", "aside", "form"]):
            tag.decompose()
        paras = []
        for p in soup.find_all("p"):
            t = " ".join(p.get_text(" ", strip=True).split())
            if len(t) > 60 and "subscribe" not in t.lower():
                paras.append(t)
        return paras
    except ImportError:
        return [t.strip() for t in re.findall(r"<p[^>]*>(.*?)</p>", html, flags=re.S | re.I)
                if len(t.strip()) > 60]


def main() -> int:
    parseur = argparse.ArgumentParser(description="Extraire le texte d'articles libres d'accès.")
    parseur.add_argument("urls", nargs="+", help="URLs des articles à lire")
    parseur.add_argument("--sortie", default=str(SORTIE_DEFAUT))
    parseur.add_argument("--max-caracteres", type=int, default=3500,
                         help="caractères conservés par article (défaut 3500)")
    args = parseur.parse_args()

    try:
        import certifi  # noqa: PLC0415 — optionnel

        contexte = ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        contexte = ssl.create_default_context()

    sortie = Path(args.sortie)
    sortie.parent.mkdir(exist_ok=True)
    bilans: list[str] = []
    morceaux: list[str] = []

    for url in args.urls:
        entete = f"==================== {url} ===================="
        morceaux.append(entete)
        try:
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            with urllib.request.urlopen(req, timeout=TIMEOUT_S, context=contexte) as rep:
                html = rep.read().decode("utf-8", errors="replace")
            paras = extraire_paragraphes(html)
            if not paras:
                morceaux.append("AUCUN PARAGRAPHE EXTRACTIBLE (accès limité ou page non textuelle) "
                                "— ne pas contourner : mentionner la limite d'accès.")
                bilans.append(f"⚠️ {url} : aucun texte extrait")
            else:
                texte = "\n".join(paras)[: args.max_caracteres]
                morceaux.append(texte)
                morceaux.append(f"[{len(paras)} paragraphes]")
                bilans.append(f"✅ {url} : {len(paras)} paragraphes")
        except Exception as erreur:  # noqa: BLE001 — un article doit pas bloquer les autres
            morceaux.append(f"ÉCHEC D'ACCÈS ({erreur}) — ne pas contourner : "
                            "mentionner la limite d'accès, résumer depuis le titre uniquement.")
            bilans.append(f"⚠️ {url} : échec ({erreur})")

    sortie.write_text("\n".join(morceaux) + "\n", encoding="utf-8")
    print("\n".join(bilans))
    print(f"Texte extrait : {sortie}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
