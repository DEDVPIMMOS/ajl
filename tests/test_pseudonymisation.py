"""Contrat : aucun nom du cabinet fictif ne doit apparaître dans le texte envoyé au modèle."""

import pytest

from ajl.coeur.pseudonymisation import pseudonymiser

NOMS_FICTIFS = ["Avocat Fictif Affaires", "Avocate Fictive Sociale"]


@pytest.mark.parametrize("nom", NOMS_FICTIFS)
def test_nom_fictif_absent_de_la_sortie(nom):
    texte = f"Objet : dossier de {nom}. Merci de votre retour."
    sortie, _ = pseudonymiser(texte)
    assert nom not in sortie
