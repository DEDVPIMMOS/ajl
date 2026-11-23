"""Le harnais doit passer à 100 % sur le code correct, et échouer si la pseudonymisation casse."""

import sys
from pathlib import Path

RACINE = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(RACINE / "evaluation"))

import harnais  # noqa: E402
from ajl.coeur import pipeline  # noqa: E402


def test_code_correct_score_parfait():
    rapport = harnais.evaluer(3, controle=False)
    assert all(v == 1.0 for cs in rapport["scores"].values() for v in cs.values())


def test_fuite_detectee(monkeypatch):
    monkeypatch.setattr(pipeline, "pseudonymiser",
                        lambda texte, registre=None, table=None, detecteur=None: (texte, {}))
    rapport = harnais.evaluer(3, controle=False)
    assert rapport["scores"]["courrier_cph"]["aucun_nom_brut_a_l_agent"] < 1.0
