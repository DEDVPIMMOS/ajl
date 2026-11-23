"""Contrat : la destination ne possède aucune méthode d'envoi ou de suppression."""

from ajl.adaptateurs.destination_brouillon import DestinationBrouillon


def test_aucune_methode_d_envoi():
    interdits = ["envoyer", "send", "supprimer", "delete"]
    methodes = [m for m in dir(DestinationBrouillon) if not m.startswith("_")]
    for m in methodes:
        assert not any(i in m.lower() for i in interdits), m
