# Passation AJL — reprendre le projet depuis GitHub

Ce document permet à n'importe quel associé, sur son propre compte Claude, de reprendre
le projet sans rien d'autre que le dépôt `DEDVPIMMOS/ajl`.

## 1. Accès

1. Le dépôt appartient au compte GitHub `DEDVPIMMOS`, celui de l'associé. Arthus doit y être ajouté comme collaborateur par l'associé (Settings → Collaborators).
2. Sur son compte Claude : connecter GitHub (Settings → Connectors), puis demander à Claude d'ajouter `DEDVPIMMOS/ajl` avec accès lecture/écriture.
3. Premier contact avec le dépôt : lire ce document, puis `docs/feuille_de_route.md`.

## 2. Où on en est (à jour au 23 novembre 2026)

| Élément | État | Où le trouver |
|---|---|---|
| Pseudonymisation (registre, regex, détecteur Presidio optionnel) | Fait | `src/ajl/coeur/` |
| Pipeline bout en bout, un agent (courrier CPH) | Fait | `src/ajl/coeur/pipeline.py` |
| Cabinet fictif (3 avocats, 12 dossiers, 24 e-mails par graine) | Fait | `cabinet-fictif/` |
| Harnais d'évaluation avec jeu de contrôle réservé | Fait | `evaluation/harnais.py` |
| Licences des repos de référence | Vérifiées | `references/REFERENCES.md` |
| Agents suivants (liste de douleur) | Pas commencé | `docs/feuille_de_route.md` |
| Déploiement | En pause, sur demande | ci-dessous |

Tests : `python3 -m pytest` doit donner 26 réussis et 1 ignoré (le test d'isolation, à écrire en semaine 2).

## 3. Règles qui ne changent pas

- Aucune donnée personnelle ne sort du poste sans pseudonymisation.
- Les agents produisent des brouillons. Aucun envoi, aucune suppression.
- Le registre des noms vient du profil du dossier, jamais du code.
- Côté employeur uniquement.
- Aucun contenu de négociation ou de discussion entre associés dans ce dépôt.

## 4. Repos de référence

Sous licence permissive, utilisables : `Document-Creation` (Apache 2.0), `privaite` (BSD-3),
`rag-copropriete`, `legal-skills-france`, `Trazomo-Synthetic-Data`, `pii-redaction`,
`dila-sync`, `lebanese-legislation` (MIT), `fr-eli-mcp`, `librejustice` (Apache 2.0).
Données juridiques : `LawCodex/fr`, textes sous Licence Ouverte 2.0.
Sans licence, lecture seule : `create_fake_data`, `Outlook-Graph-API-Integration`,
`actia-frugal-rag`, `francoisplancke/code`.

## 5. Reprise pas à pas

```bash
git clone https://github.com/DEDVPIMMOS/ajl.git
cd ajl
python3 -m pip install --break-system-packages pytest
python3 -m pytest
python3 evaluation/harnais.py --cas 50
```

Pour Presidio (optionnel, détection de noms) :

```bash
python3 -m pip install --break-system-packages presidio-analyzer spacy
python3 -m spacy download fr_core_news_md
```

## 6. Plan de la semaine du 30 novembre 2026 (détail dans `docs/plan_complet.md`)

| Jour | Action | Responsable |
|---|---|---|
| Lundi | Ajouter l'associé comme collaborateur sur le dépôt | Arthus |
| Lundi | Tester la reprise depuis le compte de l'associé (section 5) | Associé |
| Mardi | Agent `courrier_confrere` : gabarit, scores dans le harnais | Claude |
| Mardi | Télécharger les jeux LEGI open data sur le Mac, hors dépôt | Arthus |
| Mercredi | Agents `tampon_numerotation` et `renommage_pieces` | Claude |
| Jeudi | Agent `bordereau`, puis mise à jour des références de scores | Claude |
| Jeudi | Relecture juridique : secret professionnel, RIN art. 4 | Arthus, avec un avocat |
| Vendredi | Revue du harnais avec l'associé, décision sur la semaine 2 | Ensemble |

## 7. Déploiement (en pause, à reprendre sur décision)

Étapes prévues, dans l'ordre. Rien n'est déclenché avant la décision.

1. Exécution locale sur le Mac, cabinet fictif uniquement.
2. Pipeline d'e-mails via n8n en local, sans envoi.
3. Accès OneDrive local via Apitel, périmètre strict des deux utilisateurs.
4. Test pilote de lecture seule avec Olivia, sur ses propres dossiers.
5. Écriture de brouillons seulement, après validation juridique.

Pré-requis avant l'étape 3 : accord d'Apitel, validation juridique, périmètre écrit.

## 8. Décisions en attente

- Choix du modèle de langue : local (Ollama, Qwen 2.5 7B) ou API européenne.
- Cadre juridique et capital avant le 13 décembre 2026 (candidature France Legaltech).
- Étendue de la phrase de `CLAUDE.md` sur les programmes de l'associé : reformulation à valider avant publication.
