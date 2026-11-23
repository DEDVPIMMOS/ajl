"""Enchaîne : e-mail -> pseudonymisation -> agent -> réinsertion -> brouillon.

Le pipeline ne sait pas envoyer quoi que ce soit : il s'arrête au brouillon.
"""

from pathlib import Path

from ajl.adaptateurs.destination_brouillon import DestinationBrouillon
from ajl.agents import courrier_cph
from ajl.coeur.pseudonymisation import pseudonymiser


def _detecteur_par_defaut():
    """Presidio si installé, sinon None : le registre seul sert alors."""
    try:
        from ajl.coeur.detection_noms import detecter_noms
        return detecter_noms
    except ImportError:
        return None
from ajl.coeur.reinsertion import reinserer

AGENTS = {
    "courrier_cph": courrier_cph.preparer,
}


def executer(
    tache_id: str,
    email: dict,
    profil: dict,
    sortie: Path,
    registre: list[str] | None = None,
    detecteur=_detecteur_par_defaut(),
) -> Path:
    if tache_id not in AGENTS:
        raise ValueError(f"Tâche non implémentée : {tache_id}")

    # 1. Pseudonymisation : l'agent ne voit que le texte masqué.
    # Tous les champs de texte sont masqués : corps, sujet, expéditeur, destinataire.
    champs = ["sujet", "corps", "de", "a"]
    table: dict[str, str] = {}
    email_pseudo = dict(email)
    for champ in champs:
        if champ in email:
            email_pseudo[champ], _ = pseudonymiser(email[champ], registre, table, detecteur=detecteur)

    # 2. Agent : produit un brouillon avec des marqueurs.
    brouillon_pseudo = AGENTS[tache_id](email_pseudo, profil)

    # 3. Réinsertion locale, puis écriture du brouillon.
    brouillon = reinserer(brouillon_pseudo, table)
    destination = DestinationBrouillon(sortie)
    return destination.creer_brouillon(
        nom=f"{email['id']}_{tache_id}",
        sujet=f"Brouillon — {email['sujet']}",
        corps=brouillon,
    )
