"""Agent : brouillon de courrier d'accompagnement au conseil de prud'hommes.

Règles :
- l'agent ne reçoit que du texte déjà pseudonymisé (marqueurs [PERSONNE_n], etc.) ;
- il n'a accès ni à la messagerie, ni aux identifiants ;
- il ne produit qu'un brouillon, avec la mention de validation obligatoire ;
- la formule d'appel et la signature viennent du profil de l'avocat, jamais d'un modèle.

Version actuelle : modèle de texte fixe. L'appel à un modèle externe viendra plus tard,
derrière la même interface.
"""

MENTION = "BROUILLON — À VALIDER PAR L'AVOCAT"


def preparer(email: dict, profil: dict) -> str:
    """Renvoie le brouillon, avec les marqueurs de pseudonymisation tels qu'ils arrivent."""
    dossier = email.get("dossier_id", "non précisé")
    objet = email.get("sujet", "Dossier")
    formule = profil.get("formule_appel", "Maître,")
    signature = profil.get("signature", "L'avocat")

    corps = (
        f"{formule}\n\n"
        f"Nous faisons suite à votre message du dossier {dossier} ({objet}).\n\n"
        f"Veuillez trouver ci-joint le bordereau des pièces que nous produisons, "
        f"ainsi que les observations de notre client.\n\n"
        f"Nous restons à votre disposition.\n\n"
        f"{signature}"
    )
    return f"{MENTION}\n\n{corps}"
