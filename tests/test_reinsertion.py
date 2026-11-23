"""Contrat : pseudonymiser puis réinsérer restitue le texte d'origine."""

import pytest

from ajl.coeur.pseudonymisation import pseudonymiser
from ajl.coeur.reinsertion import reinserer


@pytest.mark.skip(reason="Pseudonymisation à implémenter")
def test_aller_retour():
    texte = "Dossier de Avocat Fictif Affaires, réf. 12."
    pseudo, table = pseudonymiser(texte)
    assert reinserer(pseudo, table) == texte
