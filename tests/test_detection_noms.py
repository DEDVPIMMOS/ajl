"""Détecteur Presidio : ignoré proprement si la bibliothèque ou le modèle manque."""

import pytest

from ajl.coeur.pseudonymisation import pseudonymiser

presidio = pytest.importorskip("presidio_analyzer")
from ajl.coeur.detection_noms import detecter_noms  # noqa: E402

try:
    detecter_noms("test")
except Exception as exc:  # modèle spaCy fr absent
    pytest.skip(f"modèle fr indisponible : {exc}", allow_module_level=True)


CAS = [
    "Madame Solène Bertrand-Vautrin est salariée depuis 2019.",
    "Le salarié, Brice Kerhervé-Doucet, réclame des heures supplémentaires.",
    "Le témoin Anouk Pellerin-Yacoub a signé la déclaration.",
]


@pytest.mark.parametrize("texte", CAS)
def test_nom_non_registre_masque_avec_presidio(texte):
    sortie, table = pseudonymiser(texte, registre=[], detecteur=detecter_noms)
    for nom in ["Solène Bertrand-Vautrin", "Brice Kerhervé-Doucet", "Anouk Pellerin-Yacoub"]:
        if nom in texte:
            assert nom not in sortie
    assert any(v for v in table.values())


def test_sans_detecteur_comportement_inchange():
    texte = "Le salarié Brice Kerhervé-Doucet réclame."
    sortie, table = pseudonymiser(texte, registre=[])
    assert "Brice Kerhervé-Doucet" in sortie
    assert table == {}
