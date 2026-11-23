"""Contrat : aucun nom du cabinet fictif ne doit apparaître dans le texte envoyé au modèle."""

import pytest

from ajl.coeur.pseudonymisation import pseudonymiser

NOMS_FICTIFS = ["Avocat Fictif Affaires", "Avocate Fictive Sociale"]


@pytest.mark.parametrize("nom", NOMS_FICTIFS)
def test_nom_fictif_absent_de_la_sortie(nom):
    texte = f"Objet : dossier de {nom}. Merci de votre retour."
    sortie, _ = pseudonymiser(texte)
    assert nom not in sortie


def test_email_et_telephone_masques():
    texte = "Écrire à jean.dupont@exemple.fr ou appeler le 01 42 00 00 00."
    sortie, table = pseudonymiser(texte)
    assert "jean.dupont@exemple.fr" not in sortie
    assert "01 42 00 00 00" not in sortie
    assert set(table.values()) >= {"jean.dupont@exemple.fr", "01 42 00 00 00"}


def test_meme_valeur_meme_marqueur():
    texte = "Avocat Fictif Affaires écrit. Avocat Fictif Affaires relance."
    sortie, table = pseudonymiser(texte)
    assert sortie.count("[PERSONNE_1]") == 2
    assert len(table) == 1
