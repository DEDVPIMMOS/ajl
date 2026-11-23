"""Génère le cabinet fictif : avocats, dossiers et e-mails inventés.

Tout est fictif. Les adresses utilisent le domaine réservé `.example`,
qui ne peut appartenir à personne. Le germe fixe rend les résultats reproductibles.

Usage :
    python3 cabinet-fictif/generateur.py            # écrit dans cabinet-fictif/donnees/
"""

import json
import random
from pathlib import Path

DOMAINE = "cabinet-fictif.example"

AVOCATS = [
    {"id": "avocat_affaires", "prenom": "Avocat", "nom": "Fictif Affaires", "specialite": "affaires"},
    {"id": "avocate_sociale", "prenom": "Avocate", "nom": "Fictive Sociale", "specialite": "social"},
    {"id": "avocat_generaliste", "prenom": "Avocat", "nom": "Fictif Généraliste", "specialite": "generaliste"},
]

CLIENTS = [
    "Société Exemple Alpha",
    "Société Exemple Bêta",
    "Société Exemple Gamma",
    "Société Exemple Delta",
]

SALARIES = [
    "Salarié Fictif Un",
    "Salariée Fictive Deux",
    "Salarié Fictif Trois",
]

OBJETS = {
    "social": ["contestation de licenciement", "rupture conventionnelle", "heures supplémentaires"],
    "affaires": ["cession de parts", "pacte d'associés", "due diligence"],
    "generaliste": ["bail commercial", "recouvrement", "contrat de prestation"],
}

GRAINE = 42


def generer_dossiers(graine: int = GRAINE) -> list[dict]:
    rnd = random.Random(graine)
    dossiers = []
    for i, avocat in enumerate(AVOCATS):
        for j in range(4):
            specialite = avocat["specialite"]
            client = rnd.choice(CLIENTS)
            dossiers.append({
                "id": f"D{i + 1}{j + 1:02d}",
                "avocat_id": avocat["id"],
                "client": client,
                "adverse": rnd.choice(SALARIES) if specialite == "social" else f"Partie Fictive {j + 1}",
                "objet": rnd.choice(OBJETS[specialite]),
                "statut": rnd.choice(["ouvert", "audience_prevue", "clos"]),
            })
    return dossiers


def generer_emails(dossiers: list[dict], graine: int = GRAINE) -> list[dict]:
    rnd = random.Random(graine + 1)
    emails = []
    for dossier in dossiers:
        for k in range(2):
            avocat_slug = dossier["avocat_id"].replace("_", ".")
            emails.append({
                "id": f"{dossier['id']}-M{k + 1}",
                "dossier_id": dossier["id"],
                "de": f"contact.{dossier['adverse'].lower().replace(' ', '.')}@{DOMAINE}",
                "a": f"{avocat_slug}@{DOMAINE}",
                "sujet": f"Suivi : {dossier['objet']}",
                "corps": (
                    f"Bonjour Maître,\n\nJe fais suite à notre échange concernant le dossier "
                    f"{dossier['id']} ({dossier['objet']}). Pouvez-vous me confirmer la date "
                    f"de réception de nos pièces ? Référence interne {rnd.randint(1000, 9999)}.\n\n"
                    f"Cordialement,\n{dossier['adverse']}"
                ),
            })
    return emails


def generer(sortie: Path | None = None, graine: int = GRAINE) -> dict:
    dossier_sortie = sortie or Path(__file__).parent / "donnees"
    dossier_sortie.mkdir(parents=True, exist_ok=True)
    dossiers = generer_dossiers(graine)
    emails = generer_emails(dossiers, graine)
    donnees = {"avocats": AVOCATS, "dossiers": dossiers, "emails": emails}
    (dossier_sortie / "cabinet.json").write_text(
        json.dumps(donnees, ensure_ascii=False, indent=2), encoding="utf-8"
    )
    return donnees


if __name__ == "__main__":
    resultat = generer()
    print(f"{len(resultat['avocats'])} avocats, {len(resultat['dossiers'])} dossiers, "
          f"{len(resultat['emails'])} e-mails écrits dans cabinet-fictif/donnees/")
