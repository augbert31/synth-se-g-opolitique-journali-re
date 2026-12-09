#!/usr/bin/env python3
"""Assemble la synthèse quotidienne : reclassements + bloc rédigé + annexe.

Usage :
    .venv/Scripts/python scripts/assembler.py syntheses/AAAA-MM-JJ.md syntheses/_bloc.md \
        [--reclass "sous-chaine=macro" ...]

Opérations, dans l'ordre :
1. reclasse les items dont le titre contient « sous-chaine » vers la section
   cible (macro | geopolitique | marches), marqués « *(reclassé manuellement)* »,
   et recompte les en-têtes de section ;
2. remplace les sections à compléter (de « ## Synthèse du jour » jusqu'au
   séparateur « --- » précédant le rapport) par le contenu du bloc rédigé ;
3. déplace la collecte brute en ANNEXE après le bloc (synthèse détaillée
   d'abord, items bruts ensuite) ;
4. supprime le fichier bloc temporaire.
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

TITRES = {"macro": "Macro-économie", "geopolitique": "Géopolitique", "marches": "Marchés"}


def normaliser(texte: str) -> str:
    return texte.replace("\xa0", " ") if texte else texte


def bornes(lines: list[str], nom: str) -> tuple[int, int]:
    for i, l in enumerate(lines):
        if l and l.startswith(f"## {nom} ("):
            fin = next((j for j in range(i + 1, len(lines))
                        if lines[j] and lines[j].startswith("## ")), len(lines))
            return i, fin
    raise KeyError(nom)


def reclasse(lines: list[str], sous_chaine: str, cible: str) -> bool:
    """Déplace le premier item contenant sous_chaine vers la section cible."""
    if cible not in TITRES:
        raise ValueError(f"section inconnue : {cible}")
    for nom, nom_cible in [(v, k) for k, v in TITRES.items()]:
        deb, fin = bornes(lines, nom)
        for i in range(deb + 1, fin):
            if lines[i] is None or not lines[i].startswith("- **"):
                continue
            if sous_chaine in normaliser(lines[i]):
                if nom_cible == cible:
                    return False  # déjà bien placé
                deplacee = lines[i] + " *(reclassé manuellement)*"
                lines[i] = None  # type: ignore[assignment]
                _, fin_cible = bornes(lines, TITRES[cible])
                k = fin_cible - 1
                while k > bornes(lines, TITRES[cible])[0] and (
                    lines[k] is None or not lines[k].startswith("- **")):
                    k -= 1
                lines[k + 1:k + 1] = [deplacee]
                return True
    raise KeyError(f"item introuvable : {sous_chaine}")


def recompte(lines: list[str]) -> None:
    for nom in TITRES.values():
        deb, fin = bornes(lines, nom)
        n = sum(1 for x in lines[deb + 1:fin] if x and x.startswith("- **"))
        lines[deb] = f"## {nom} ({n})"


def main() -> int:
    parseur = argparse.ArgumentParser(description="Assembler la synthèse quotidienne.")
    parseur.add_argument("fichier", help="syntheses/AAAA-MM-JJ.md")
    parseur.add_argument("bloc", help="fichier markdown du bloc rédigé (synthèse + impact + points)")
    parseur.add_argument("--reclass", nargs="*", default=[],
                        help='reclassements : "sous-chaine=section"')
    args = parseur.parse_args()

    fichier = Path(args.fichier)
    bloc = Path(args.bloc)
    lines = fichier.read_text(encoding="utf-8").splitlines()
    nb_items = sum(1 for l in lines if l.startswith("- **"))

    # 1. reclassements
    for spec in args.reclass:
        sous_chaine, egal, cible = spec.rpartition("=")
        if not egal:
            print(f"Ignoré (format attendu sous-chaine=section) : {spec}", file=sys.stderr)
            continue
        reclasse(lines, sous_chaine, cible.strip())
    lines = [l for l in lines if l is not None]
    recompte(lines)

    # 2. découpage
    i_macro = next(i for i, l in enumerate(lines) if l.startswith(f"## {TITRES['macro']} ("))
    i_synth = next(i for i, l in enumerate(lines) if l == "## Synthèse du jour")
    i_rapport = next(i for i, l in enumerate(lines) if l.startswith("### Rapport de collecte"))
    entete = lines[:i_macro]
    collecte = lines[i_macro:i_synth]
    rapport = lines[i_rapport - 1:]  # comprend le « --- » précédant le rapport

    contenu_bloc = bloc.read_text(encoding="utf-8").splitlines()

    # 3. remontage : synthèse d'abord, collecte brute en annexe
    annexe = (["", "---", "",
               f"## Annexe — collecte brute du jour ({nb_items} items classés automatiquement)",
               ""] + collecte + ["", "---", ""])
    nouveau = entete + contenu_bloc + annexe + rapport

    data = re.sub(r"\r+\n", "\r\n", "\r\n".join(nouveau) + "\r\n")
    fichier.write_bytes(data.encode("utf-8"))
    bloc.unlink()
    print(f"Assemblé : {fichier} ({nb_items} items, {len(args.reclass)} reclassements)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
