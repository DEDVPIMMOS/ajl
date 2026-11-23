"""Remplace les données personnelles par des marqueurs avant tout envoi au modèle.

Contrat :
- pseudonymiser(texte) -> (texte_pseudonymise, table) ; table lie marqueur -> valeur réelle.
- la table ne quitte jamais le poste.
"""


def pseudonymiser(texte: str) -> tuple[str, dict[str, str]]:
    raise NotImplementedError("Pseudonymisation à écrire.")
