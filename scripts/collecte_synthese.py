#!/usr/bin/env python3
"""Collecte quotidienne d'actualités géo-économiques — École Trading.

Lit les flux RSS déclarés dans sources/flux.json, extrait les items publiés
dans les N dernières heures, élimine les doublons, classe les items en trois
sections (macro-économie, géopolitique, marchés) et génère une ébauche de
synthèse datée : syntheses/AAAA-MM-JJ.md.

Charte du projet :
- uniquement des flux RSS publics et gratuits (aucun scraping de pages web) ;
- une seule requête HTTP par flux et par exécution, avec User-Agent explicite ;
- aucun contournement de paywall : seuls titre, lien et date sont utilisés ;
- aucun secret, aucune clé API.

Dépendances (optionnelles) : feedparser et certifi, installables dans le venv
local du projet (.venv). En leur absence, un parseur RSS/Atom de repli basé sur
la bibliothèque standard est utilisé.

Usage :
    .venv/Scripts/python scripts/collecte_synthese.py [--heures 24] [--force]
"""

from __future__ import annotations

import argparse
import email.utils
import json
import re
import ssl
import sys
import unicodedata
import urllib.request
import xml.etree.ElementTree as ET
from dataclasses import dataclass
from datetime import datetime, timedelta, timezone
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
FICHIER_FLUX = RACINE / "sources" / "flux.json"
DOSSIER_SYNTHESES = RACINE / "syntheses"

USER_AGENT = "EcoleTrading-CollecteRSS/1.0 (projet pedagogique; flux RSS publics uniquement)"
TIMEOUT_S = 25

SECTIONS = ["macro", "geopolitique", "marches"]
TITRES_SECTIONS = {
    "macro": "Macro-économie",
    "geopolitique": "Géopolitique",
    "marches": "Marchés",
}

# Mots-clés (minuscules, sans accents) pour affiner le classement.
# Un item est classé dans la première section dont un mot-clé apparaît dans le titre ;
# à défaut, on utilise la section par défaut du flux.
MOTS_CLES = {
    "geopolitique": [
        "guerre", "conflit", "sanction", "otan", "nato", "ukraine", "gaza",
        "israel", "iran", "taiwan", "diplomat", "sommet", "g7", "g20", "onu",
        "militaire", "armee", "missile", "election", "elections", "terroris",
        "tarif", "douanier", "embargo", "geopolit",
    ],
    "marches": [
        "bourse", "wall street", "nasdaq", "dow", "s&p", "cac 40", "ftse",
        "action", "actions", "obligat", "taux", "euro/dollar", "dollar",
        "devise", "change", "or ", "petrole", "brent", "cryptocurrency",
        "bitcoin", "crypto", "ipo", "dividende", "resultat trimestriel",
        "earnings", "hedge", "wall street", "marche", "marches financiers",
    ],
    "macro": [
        "inflation", "pib", "gdp", "croissance", "chomage", "unemployment",
        "emploi", "fed", "bce", "ecb", "banque centrale", "central bank",
        "taux directeur", "interet", "budget", "deficit", "impot", "tax",
        "recession", "consumption", "consommation", "productivite",
        "productivity", "dette", "debt", "snb", "bank of england",
    ],
}


@dataclass
class Item:
    titre: str
    lien: str
    date: datetime | None
    source: str
    langue: str
    section: str

    @property
    def cle_titre(self) -> str:
        """Titre normalisé pour la déduplication."""
        t = unicodedata.normalize("NFKD", self.titre)
        t = "".join(c for c in t if not unicodedata.combining(c))
        t = re.sub(r"[^a-z0-9 ]", " ", t.lower())
        return re.sub(r"\s+", " ", t).strip()


def sans_accents(texte: str) -> str:
    n = unicodedata.normalize("NFKD", texte)
    return "".join(c for c in n if not unicodedata.combining(c)).lower()


# --------------------------------------------------------------------------- #
# Récupération et analyse des flux
# --------------------------------------------------------------------------- #

def recuperer(url: str) -> bytes:
    """Une seule requête HTTP, avec User-Agent explicite et timeout."""
    req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
    contexte = None
    try:
        import certifi  # noqa: PLC0415 — optionnel

        contexte = ssl.create_default_context(cafile=certifi.where())
    except ImportError:
        contexte = ssl.create_default_context()
    with urllib.request.urlopen(req, timeout=TIMEOUT_S, context=contexte) as rep:
        return rep.read()


def analyser(data: bytes, langue: str) -> list[tuple[str, str, datetime | None]]:
    """Retourne [(titre, lien, date publiée)] via feedparser ou le repli stdlib."""
    try:
        import feedparser  # noqa: PLC0415 — optionnel

        flux = feedparser.parse(data)
        items = []
        for e in flux.entries:
            dt = None
            st = e.get("published_parsed") or e.get("updated_parsed")
            if st:
                dt = datetime(*st[:6], tzinfo=timezone.utc)
            items.append((e.get("title", "").strip(), e.get("link", "").strip(), dt))
        if items:
            return items
    except ImportError:
        pass
    return analyser_stdlib(data)


def analyser_stdlib(data: bytes) -> list[tuple[str, str, datetime | None]]:
    """Parseur de repli RSS 2.0 / Atom, bibliothèque standard uniquement."""
    items: list[tuple[str, str, datetime | None]] = []
    racine = ET.fromstring(data)

    def _date(texte: str | None) -> datetime | None:
        if not texte:
            return None
        try:
            return datetime.fromisoformat(texte.replace("Z", "+00:00"))
        except ValueError:
            try:
                return email.utils.parsedate_to_datetime(texte)
            except (TypeError, ValueError):
                return None

    ns = {"atom": "http://www.w3.org/2005/Atom"}
    for entree in racine.findall(".//atom:entry", ns):
        lien = ""
        for lien_el in entree.findall("atom:link", ns):
            lien = lien_el.get("href", lien)
            if lien_el.get("rel", "alternate") == "alternate":
                break
        items.append((
            (entree.findtext("atom:title", "", ns) or "").strip(),
            lien,
            _date(entree.findtext("atom:updated", None, ns) or entree.findtext("atom:published", None, ns)),
        ))
    if not items:  # RSS 2.0
        for it in racine.iter("item"):
            titre = (it.findtext("title") or "").strip()
            lien = (it.findtext("link") or it.findtext("guid") or "").strip()
            items.append((titre, lien, _date(it.findtext("pubDate"))))
    return items


def classer(titre: str, section_defaut: str) -> str:
    t = sans_accents(titre)
    for section in ("geopolitique", "marches", "macro"):
        if any(mot in t for mot in MOTS_CLES[section]):
            return section
    return section_defaut if section_defaut in SECTIONS else "macro"


# --------------------------------------------------------------------------- #
# Génération de l'ébauche
# --------------------------------------------------------------------------- #

def formater_date(dt: datetime | None) -> str:
    return dt.strftime("%d/%m/%Y %H:%M UTC") if dt else "date non précisée"


def generer_markdown(jour: datetime, items: list[Item], rapport: list[str]) -> str:
    lignes = [
        f"# Synthèse du jour — {jour:%Y-%m-%d}",
        "",
        "> Ébauche générée automatiquement par `scripts/collecte_synthese.py` "
        f"le {jour:%d/%m/%Y à %H:%M} (UTC).",
        "> Sources : flux RSS publics et gratuits listés dans `sources/sources.md`. "
        "Chaque item cite sa source et sa date de publication.",
        "",
    ]
    for section in SECTIONS:
        section_items = [i for i in items if i.section == section]
        lignes.append(f"## {TITRES_SECTIONS[section]} ({len(section_items)})")
        lignes.append("")
        if not section_items:
            lignes.append("_(aucun item sur la période)_")
        for it in section_items:
            lignes.append(
                f"- **{it.titre}** — [{it.source}]({it.lien}) · publié le {formater_date(it.date)} · lang : {it.langue}"
            )
        lignes.append("")
    lignes += [
        "## Synthèse du jour",
        "",
        "_(À compléter par le Collecteur : analyse factuelle des principaux thèmes, "
        "en distinguant **fait**, **interprétation** et **opinion**.)_",
        "",
        "## Impact sur les cours — lecture qualitative",
        "",
        "_(À compléter par le Collecteur : pour chaque société/actif coté concerné par les "
        "actualités du jour, décrire l'impact qualitatif **rapporté par les sources** sur le "
        "cours (souvent intraday, non clôturé). Pas de chiffre inventé : si aucun mouvement "
        "n'est rapporté, le dire. Ce n'est pas un conseil d'investissement.)_",
        "",
        "## Points à observer demain",
        "",
        "_(À compléter par le Collecteur : 2–3 points à suivre.)_",
        "",
        "---",
        "",
        "### Rapport de collecte",
        "",
        *(f"- {l}" for l in rapport),
        "",
    ]
    return "\n".join(lignes)


# --------------------------------------------------------------------------- #
# Programme principal
# --------------------------------------------------------------------------- #

def main() -> int:
    parseur = argparse.ArgumentParser(description="Collecte RSS → ébauche de synthèse quotidienne.")
    parseur.add_argument("--heures", type=int, default=24,
                         help="fenêtre de collecte en heures (défaut : 24)")
    parseur.add_argument("--force", action="store_true",
                         help="écraser la synthèse du jour si elle existe déjà")
    args = parseur.parse_args()

    maintenant = datetime.now(timezone.utc)
    limite = maintenant - timedelta(hours=args.heures)
    jour_fichier = datetime.now().strftime("%Y-%m-%d")
    fichier_sortie = DOSSIER_SYNTHESES / f"{jour_fichier}.md"
    DOSSIER_SYNTHESES.mkdir(exist_ok=True)
    if fichier_sortie.exists() and not args.force:
        print(f"Refus : {fichier_sortie} existe déjà (utilisez --force pour l'écraser).")
        return 1

    try:
        config = json.loads(FICHIER_FLUX.read_text(encoding="utf-8"))
    except FileNotFoundError:
        print(f"Erreur : {FICHIER_FLUX} introuvable.")
        return 2

    rapport: list[str] = []
    vus_titres: set[str] = set()
    vus_liens: set[str] = set()
    items: list[Item] = []
    total_flux, flux_ok = 0, 0

    for flux in config.get("flux", []):
        total_flux += 1
        nom, url = flux["nom"], flux["url"]
        try:
            data = recuperer(url)
            entrees = analyser(data, flux.get("langue", "en"))
        except Exception as erreur:  # noqa: BLE001 — un flux en panne ne doit pas tout arrêter
            rapport.append(f"⚠️ {nom} : échec ({erreur})")
            continue
        ajoutes = 0
        for titre, lien, date in entrees:
            if not titre:
                continue
            if date is not None and date < limite:
                continue
            it = Item(titre, lien, date, nom, flux.get("langue", "?"), classer(titre, flux.get("section_defaut", "macro")))
            if it.cle_titre in vus_titres or (lien and lien in vus_liens):
                continue
            vus_titres.add(it.cle_titre)
            if lien:
                vus_liens.add(lien)
            items.append(it)
            ajoutes += 1
        flux_ok += 1
        rapport.append(f"✅ {nom} : {len(entrees)} entrées lues, {ajoutes} retenues.")

    items.sort(key=lambda i: (i.section, i.date or limite, i.source))
    rapport.append(
        f"Bilan : {flux_ok}/{total_flux} flux répondants, {len(items)} items retenus "
        f"sur les {args.heures} dernières heures."
    )

    contenu = generer_markdown(maintenant, items, rapport)
    fichier_sortie.write_text(contenu, encoding="utf-8")
    print(f"Ébauche écrite : {fichier_sortie} ({len(items)} items, {flux_ok}/{total_flux} flux OK).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
