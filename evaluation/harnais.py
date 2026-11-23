"""Harnais d'évaluation des agents sur le cabinet fictif.

Principe repris de rag-copropriete (jeu de mise au point séparé du jeu de contrôle,
mesures par agent, comparaison à des résultats commités) : ici les cas sont générés
par graine, donc le jeu de contrôle est une plage de graines réservée (>= 100000).

Contrôles automatiques, pour chaque brouillon produit :
- aucun nom du registre ni aucune adresse brute dans ce que l'agent reçoit ;
- la mention « BROUILLON — À VALIDER PAR L'AVOCAT » est présente ;
- la signature du profil est présente ;
- aucun marqueur non réinséré ne subsiste dans la sortie.

Usage :
    python3 evaluation/harnais.py --cas 50            # rapide, jeu de mise au point
    python3 evaluation/harnais.py --cas 1000          # évaluation complète
    python3 evaluation/harnais.py --controle --cas 200  # plage réservée
    python3 evaluation/harnais.py --comparer          # échoue si un score recule
"""

import argparse
import importlib.util
import json
import sys
import tempfile
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE / "src"))

from ajl.agents import courrier_cph  # noqa: E402
from ajl.coeur import pipeline  # noqa: E402
from ajl.coeur.registre import NOMS_FICTIFS  # noqa: E402

PROFIL = {"formule_appel": "Maître,", "signature": "Avocat Fictif Affaires"}
MENTION = "BROUILLON — À VALIDER PAR L'AVOCAT"
DEBUT_CONTROLE = 100000
RESULTATS = RACINE / "evaluation" / "resultats"


def _generateur():
    spec = importlib.util.spec_from_file_location("gen", RACINE / "cabinet-fictif" / "generateur.py")
    gen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gen)
    return gen


def _cas(gen, graines):
    for graine in graines:
        dossiers = gen.generer_dossiers(graine)
        for email in gen.generer_emails(dossiers, graine):
            yield email


def _evaluer_un_cas(email, tmp: Path, taches) -> dict[str, dict[str, bool]]:
    resultats = {}
    for tache in taches:
        vu = {}

        def espion(email_pseudo, profil, _tache=tache):
            vu["entree"] = email_pseudo
            return AGENTS_ORIGINAUX[_tache](email_pseudo, profil)

        pipeline.AGENTS[tache] = espion
        try:
            chemin = pipeline.executer(tache, email, PROFIL, tmp, detecteur=None)
        finally:
            pipeline.AGENTS[tache] = AGENTS_ORIGINAUX[tache]
        sortie = chemin.read_text(encoding="utf-8")
        entree = " ".join(str(v) for v in vu["entree"].values() if isinstance(v, str))
        donnees_brutes = [n for n in NOMS_FICTIFS if n in entree]
        donnees_brutes += [email[c] for c in ("de", "a") if email.get(c) and email[c] in entree]
        resultats[tache] = {
            "aucun_nom_brut_a_l_agent": not donnees_brutes,
            "mention_brouillon": MENTION in sortie,
            "signature_profil": PROFIL["signature"] in sortie,
            "aucun_marqueur_orphelin": not any(m in sortie for m in ("[PERSONNE_", "[EMAIL_", "[TEL_")),
        }
    return resultats


AGENTS_ORIGINAUX = dict(pipeline.AGENTS)


def evaluer(n_cas: int, controle: bool) -> dict:
    gen = _generateur()
    debut = DEBUT_CONTROLE if controle else 0
    graines = range(debut, debut + n_cas)
    taches = list(AGENTS_ORIGINAUX)
    totaux = {t: {} for t in taches}
    n = 0
    with tempfile.TemporaryDirectory() as d:
        tmp = Path(d)
        for email in _cas(gen, graines):
            n += 1
            for tache, controles in _evaluer_un_cas(email, tmp, taches).items():
                for nom, ok in controles.items():
                    totaux[tache].setdefault(nom, [0, 0])
                    totaux[tache][nom][0] += int(ok)
                    totaux[tache][nom][1] += 1
    scores = {t: {c: round(v[0] / v[1], 4) for c, v in cs.items()} for t, cs in totaux.items()}
    return {"jeu": "controle" if controle else "mise_au_point", "cas": n, "scores": scores}


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--cas", type=int, default=50)
    p.add_argument("--controle", action="store_true")
    p.add_argument("--comparer", action="store_true")
    args = p.parse_args()

    rapport = evaluer(args.cas, args.controle)
    print(json.dumps(rapport, ensure_ascii=False, indent=2))
    RESULTATS.mkdir(parents=True, exist_ok=True)
    (RESULTATS / f"{rapport['jeu']}.json").write_text(
        json.dumps(rapport, ensure_ascii=False, indent=2), encoding="utf-8")

    if args.comparer:
        reference = RESULTATS / f"{rapport['jeu']}_reference.json"
        if not reference.exists():
            print("Pas de référence commitée : rien à comparer.")
            return
        ref = json.loads(reference.read_text(encoding="utf-8"))
        recules = [
            f"{t}.{c}: {ref['scores'][t][c]} -> {v}"
            for t, cs in rapport["scores"].items()
            for c, v in cs.items()
            if v < ref["scores"].get(t, {}).get(c, 0)
        ]
        if recules:
            print("RÉGRESSION :", *recules, sep="\n  ")
            sys.exit(1)
        print("Aucun score en recul par rapport à la référence.")


if __name__ == "__main__":
    main()
