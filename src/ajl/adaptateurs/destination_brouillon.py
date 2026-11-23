"""Destination : écrit des brouillons dans un dossier local. Jamais d'envoi.

Interdit : tout envoi, toute suppression, toute modification de règles.
Le test tests/test_pas_envoi.py vérifie ces interdits.
Version actuelle : fichiers texte locaux. L'adaptateur Outlook (brouillon) viendra ensuite.
"""

from pathlib import Path


class DestinationBrouillon:
    def __init__(self, dossier: Path):
        self.dossier = Path(dossier)
        self.dossier.mkdir(parents=True, exist_ok=True)

    def creer_brouillon(self, nom: str, sujet: str, corps: str) -> Path:
        nom_sur = "".join(c for c in nom if c.isalnum() or c in "-_") or "brouillon"
        chemin = self.dossier / f"{nom_sur}.txt"
        chemin.write_text(f"Objet : {sujet}\n\n{corps}\n", encoding="utf-8")
        return chemin
