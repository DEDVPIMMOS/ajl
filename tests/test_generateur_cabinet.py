"""Contrat : le cabinet fictif est complet, reproductible et entièrement fictif."""

import importlib.util
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("generateur", RACINE / "cabinet-fictif" / "generateur.py")
generateur = importlib.util.module_from_spec(spec)
spec.loader.exec_module(generateur)


def test_volumes():
    dossiers = generateur.generer_dossiers()
    emails = generateur.generer_emails(dossiers)
    assert len(generateur.AVOCATS) == 3
    assert len(dossiers) == 12
    assert len(emails) == 24


def test_reproductible():
    assert generateur.generer_dossiers(7) == generateur.generer_dossiers(7)


def test_adresses_toutes_fictives():
    dossiers = generateur.generer_dossiers()
    for email in generateur.generer_emails(dossiers):
        assert email["de"].endswith("@" + generateur.DOMAINE)
        assert email["a"].endswith("@" + generateur.DOMAINE)


def test_chaque_dossier_a_un_avocat_connu():
    ids = {a["id"] for a in generateur.AVOCATS}
    for dossier in generateur.generer_dossiers():
        assert dossier["avocat_id"] in ids


def test_ecriture_json(tmp_path):
    donnees = generateur.generer(sortie=tmp_path)
    assert (tmp_path / "cabinet.json").exists()
    assert len(donnees["dossiers"]) == 12
