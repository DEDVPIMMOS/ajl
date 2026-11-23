"""Contrat : deux valeurs différentes ne reçoivent jamais le même marqueur."""

from ajl.coeur.pseudonymisation import pseudonymiser
from ajl.coeur.reinsertion import reinserer


def test_deux_adresses_distinctes_restent_distinctes():
    table: dict[str, str] = {}
    de, _ = pseudonymiser("contact.partie@cabinet-fictif.example", table=table)
    a, _ = pseudonymiser("avocat.affaires@cabinet-fictif.example", table=table)
    assert de != a
    assert reinserer(de, table) == "contact.partie@cabinet-fictif.example"
    assert reinserer(a, table) == "avocat.affaires@cabinet-fictif.example"
