"""Contrat : la chaîne complète tourne sur le cabinet fictif, sans envoi, sans nom brut vers l'agent."""

import importlib.util
import json
from pathlib import Path

from ajl.agents import courrier_cph
from ajl.coeur import pipeline
from ajl.coeur.pseudonymisation import pseudonymiser

RACINE = Path(__file__).resolve().parents[1]
PROFIL = {"formule_appel": "Maître,", "signature": "Avocat Fictif Affaires"}


def _email_fictif():
    spec = importlib.util.spec_from_file_location("gen", RACINE / "cabinet-fictif" / "generateur.py")
    gen = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(gen)
    dossiers = gen.generer_dossiers()
    return gen.generer_emails(dossiers)[0]


def test_chaine_complete_ecrit_un_brouillon(tmp_path):
    email = _email_fictif()
    chemin = pipeline.executer("courrier_cph", email, PROFIL, tmp_path)
    assert chemin.exists()
    texte = chemin.read_text(encoding="utf-8")
    assert "BROUILLON — À VALIDER PAR L'AVOCAT" in texte
    assert PROFIL["signature"] in texte


def test_l_agent_ne_recoit_que_du_texte_pseudonymise(tmp_path, monkeypatch):
    email = _email_fictif()
    vus = []

    def espion(email_pseudo, profil):
        vus.append(email_pseudo)
        return courrier_cph.preparer(email_pseudo, profil)

    monkeypatch.setitem(pipeline.AGENTS, "courrier_cph", espion)
    pipeline.executer("courrier_cph", email, PROFIL, tmp_path)
    assert vus, "l'agent n'a pas été appelé"
    assert email["de"] not in json.dumps(vus[0], ensure_ascii=False)


def test_tache_inconnue_refusee(tmp_path):
    import pytest
    with pytest.raises(ValueError):
        pipeline.executer("tache_inconnue", _email_fictif(), PROFIL, tmp_path)


def test_detecteur_masque_un_nom_hors_registre(tmp_path, monkeypatch):
    """Un nom absent du registre doit être masqué quand le détecteur le reconnaît."""
    email = _email_fictif()
    email["corps"] = "Le salarié Gaspard Oulmont conteste son licenciement."
    vus = []

    def espion(email_pseudo, profil):
        vus.append(email_pseudo["corps"])
        return courrier_cph.preparer(email_pseudo, profil)

    monkeypatch.setitem(pipeline.AGENTS, "courrier_cph", espion)
    detecteur = lambda texte: ["Gaspard Oulmont"] if "Gaspard Oulmont" in texte else []
    pipeline.executer("courrier_cph", email, PROFIL, tmp_path, detecteur=detecteur)
    assert vus and "Gaspard Oulmont" not in vus[0]
