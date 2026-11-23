# Évaluation de Presidio pour la détection de noms (français)

Date : 23 novembre 2026. Textes entièrement fictifs. Modèle : `fr_core_news_md` (spaCy).

## Résultats

| Jeu | Cas | Rappel noms | Faux positifs |
|---|---|---|---|
| Cas simples (6 textes) | 5 noms | 5/5 | 0 |
| Cas durs (6 textes) | 5 noms | 5/5 | 1 (nom d'entreprise) |

## Limites constatées

- Un prénom seul (« Noémie ») n'est pas détecté.
- Un nom d'entreprise (« Harlay Fictive ») peut être pris pour une personne : sur-masquage, sans danger.
- Le titre (« Madame », « Mme ») est parfois inclus dans la portion détectée.

## Décision

Presidio est intégré comme détecteur optionnel (`ajl/coeur/detection_noms.py`).
Le registre reste la source première. Les prénoms seuls restent un risque :
ils doivent être ajoutés au registre du profil de chaque dossier.

Avant tout usage sur données réelles : rejouer ce protocole sur un échantillon
de textes réalistes, validés par l'avocat.
