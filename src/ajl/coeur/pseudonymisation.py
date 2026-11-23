"""Remplace les données personnelles par des marqueurs avant tout envoi au modèle.

Contrat :
- pseudonymiser(texte) -> (texte_pseudonymise, table) ; table lie marqueur -> valeur réelle.
- la table ne quitte jamais le poste.
- les marqueurs sont numérotés, pour qu'une même valeur reçoive toujours le même marqueur.
"""

import re
from collections.abc import Callable

from ajl.coeur.registre import NOMS_FICTIFS

# E-mails et numéros de téléphone français, en plus des entités du registre.
_REGEX = [
    ("EMAIL", re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+")),
    ("TEL", re.compile(r"(?:\+33|0)[1-9](?:[\s.-]?\d{2}){4}")),
]


def pseudonymiser(
    texte: str,
    registre: list[str] | None = None,
    table: dict[str, str] | None = None,
    detecteur: Callable[[str], list[str]] | None = None,
) -> tuple[str, dict[str, str]]:
    """Masque le texte. Passer la même `table` sur plusieurs appels garde une numérotation unique.

    `detecteur` (optionnel) renvoie des noms supplémentaires à masquer, par exemple
    detecter_noms de ajl.coeur.detection_noms. Sans lui, seul le registre sert.
    """
    noms = sorted(registre if registre is not None else NOMS_FICTIFS, key=len, reverse=True)
    table = table if table is not None else {}
    inverse: dict[str, str] = {v: k for k, v in table.items()}

    def marquer(valeur: str, type_: str) -> str:
        if valeur not in inverse:
            marqueur = f"[{type_}_{len([m for m in table if m.startswith(f'[{type_}_')]) + 1}]"
            table[marqueur] = valeur
            inverse[valeur] = marqueur
        return inverse[valeur]

    # 1. Noms du registre, du plus long au plus court.
    for nom in noms:
        if nom in texte:
            texte = texte.replace(nom, marquer(nom, "PERSONNE"))

    # 2. Détecteur optionnel (Presidio), après le registre.
    if detecteur is not None:
        for nom in sorted(set(detecteur(texte)), key=len, reverse=True):
            if nom and nom in texte:
                texte = texte.replace(nom, marquer(nom, "PERSONNE"))

    # 3. Regex : e-mails, téléphones.
    for type_, motif in _REGEX:
        texte = motif.sub(lambda m: marquer(m.group(0), type_), texte)

    return texte, table
