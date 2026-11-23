# Feuille de route AJL

Référence unique de la suite. Chaque étape est construite pour le produit final,
pas pour une simulation jetable. Statut mis à jour à chaque livraison.

## Principes qui ne bougent pas

- Aucune donnée personnelle ne sort du poste sans pseudonymisation préalable.
- Les agents produisent des brouillons, jamais d'envoi ni de suppression.
- Le registre des noms vient du profil du dossier, pas du code.
- Chaque agent est une fonction testable : texte pseudonymisé entrant, brouillon sortant.
- Côté employeur uniquement.

## Phase 1 — Harnais et cabinet fictif (sandbox)

| # | Livrable | Statut |
|---|---|---|
| 1.1 | Pseudonymisation : registre + regex + détecteur Presidio optionnel | Fait (`c5a53c1`) |
| 1.2 | Pipeline bout en bout sur le cabinet fictif, un agent | Fait (`c5a53c1`) |
| 1.3 | Harnais d'évaluation : cas générés, score automatique par agent, jeu de contrôle réservé, références commitées | Fait (`0f4c70d`) |
| 1.4 | Agents de la liste de douleur, un par un, chacun avec son score | En cours (courrier_cph seul) |

Ordre des agents (liste de douleur d'Olivia) :
1. courrier_cph (gabarit fait, à scorer)
2. courrier_confrere
3. tampon_numerotation
4. renommage_pieces
5. bordereau
6. dates_agenda et rappels (J-30, J-7, J-1)
7. archivage

Critère de sortie de phase : chaque agent atteint 100 % sur les contrôles
automatiques (aucun nom brut, marqueurs complets, mention brouillon, formule et
signature du profil) sur au moins 1 000 cas générés.

Repos étudiés pour cette phase : `rag-copropriete` (jeu de contrôle, comparaison à la
référence), `Document-Creation` (validation des marqueurs, à lire), `legal-skills-france`
(propagation d'une entité dans tout le document, à lire avant la phase 1.4).

## Phase 2 — Corpus juridique (Mac d'Arthus, puis dépôt)

| # | Livrable | Qui |
|---|---|---|
| 2.1 | Compte PISTE créé, clé transmise en privé | Arthus |
| 2.2 | Jeux LEGI téléchargés sur le Mac, déposés hors dépôt Git | Arthus |
| 2.3 | Clients d'import Judilibre et LEGI, écrits, lancés en local | Claude |
| 2.4 | Licences des repos de référence vérifiées dans `REFERENCES.md` | Claude, après accès |

## Phase 3 — Modèle local

| # | Livrable | Qui |
|---|---|---|
| 3.1 | Ollama + Qwen 2.5 7B derrière l'interface agent, sur texte pseudonymisé | Claude |
| 3.2 | Scores comparés : gabarit seul vs modèle, sur le harnais | Claude |
| 3.3 | Décision fine-tuning : seulement si l'écart mesuré le justifie | Ensemble |

## Phase 4 — Cabinet réel (après validation juridique et Apitel)

| # | Livrable | Qui |
|---|---|---|
| 4.1 | Revue juridique : secret professionnel, RIN art. 4, licence PyMuPDF (AGPL) | Arthus, avec avocat |
| 4.2 | Accès OneDrive local via Apitel, périmètre strict Mehdi et Olivia | Apitel, Joachim |
| 4.3 | Test pilote avec Olivia sur ses dossiers, données réelles, lecture seule d'abord | Olivia, Arthus |

## Bloquants connus

- Accès Apitel non planifié.
- Relecture juridique non faite.
- Collaborateur Doc non ajouté au dépôt.
