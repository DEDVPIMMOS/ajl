"""Contrats de l'agent courrier CPH, sur le cabinet fictif."""

from ajl.agents.courrier_cph import MENTION, preparer
from ajl.coeur.pseudonymisation import pseudonymiser
from ajl.coeur.reinsertion import reinserer

PROFIL = {"formule_appel": "Maître,", "signature": "Avocat Fictif Affaires"}
EMAIL = {
    "dossier_id": "D101",
    "sujet": "Suivi : cession de parts",
    "corps": "Bonjour, merci d'envoyer les pièces. Contact : avocat.fictif.affaires@cabinet-fictif.example",
}


def test_brouillon_porte_la_mention_de_validation():
    assert preparer(EMAIL, PROFIL).startswith(MENTION)


def test_formule_et_signature_viennent_du_profil():
    brouillon = preparer(EMAIL, PROFIL)
    assert "Maître," in brouillon
    assert brouillon.rstrip().endswith("Avocat Fictif Affaires")


def test_l_agent_ne_voit_aucun_nom_brut():
    # Ce qui part vers un modèle (plus tard) est le texte pseudonymisé.
    texte_pseudo, table = pseudonymiser(EMAIL["corps"] + " " + EMAIL["sujet"])
    entree = {**EMAIL, "corps": texte_pseudo}
    brouillon = preparer(entree, PROFIL)
    assert "avocat.fictif.affaires@cabinet-fictif.example" not in brouillon


def test_reinsertion_restitue_la_valeur_reelle():
    texte_pseudo, table = pseudonymiser("Écrire à avocat.fictif.affaires@cabinet-fictif.example")
    assert reinserer(texte_pseudo, table) == "Écrire à avocat.fictif.affaires@cabinet-fictif.example"
