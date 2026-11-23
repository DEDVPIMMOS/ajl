"""Détection de noms de personnes par Presidio + modèle spaCy français.

Optionnel : si presidio-analyzer ou le modèle fr_core_news_md est absent,
detecter_noms() lève ImportError et le pseudonymiseur continue avec le seul registre.

Limites mesurées sur des textes fictifs (voir docs/evaluation_presidio.md) :
- un prénom seul n'est pas détecté ;
- un nom d'entreprise peut être pris pour une personne (sur-masquage, sans danger).
"""

from functools import lru_cache


@lru_cache(maxsize=1)
def _moteur():
    from presidio_analyzer import AnalyzerEngine
    from presidio_analyzer.nlp_engine import NlpEngineProvider

    fournisseur = NlpEngineProvider(nlp_configuration={
        "nlp_engine_name": "spacy",
        "models": [{"lang_code": "fr", "model_name": "fr_core_news_md"}],
    })
    return AnalyzerEngine(nlp_engine=fournisseur.create_engine(), supported_languages=["fr"])


def detecter_noms(texte: str) -> list[str]:
    """Renvoie les portions de texte reconnues comme noms de personnes."""
    resultats = _moteur().analyze(text=texte, language="fr", entities=["PERSON"])
    return [texte[r.start:r.end] for r in resultats]
