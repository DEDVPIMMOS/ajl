"""Destination : crée des brouillons uniquement.

Interdit : tout envoi, toute suppression, toute modification de règles.
Le test tests/test_pas_envoi.py vérifie ces interdits.
"""


class DestinationBrouillon:
    def creer_brouillon(self, sujet: str, corps: str) -> None:
        raise NotImplementedError("Adaptateur Outlook (brouillon) à écrire.")
