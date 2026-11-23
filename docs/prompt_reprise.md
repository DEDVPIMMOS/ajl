# Prompt de reprise — à coller dans Claude sur le compte de l'associé

Copier le bloc ci-dessous tel quel dans une nouvelle conversation Claude, après avoir connecté GitHub
et ajouté le dépôt `DEDVPIMMOS/ajl` (lecture et écriture).

---

Tu reprends le projet AJL (employé numérique pour cabinets d'avocats) à partir du dépôt GitHub
`DEDVPIMMOS/ajl`. Ne fais rien avant d'avoir lu et confirmé l'état.

## 1. Lire, dans cet ordre

1. `docs/passation.md` : accès, état, règles, reprise pas à pas.
2. `docs/plan_complet.md` : phases, repos de référence, décisions en attente.
3. `docs/feuille_de_route.md` : livrables et critères de sortie.
4. `references/REFERENCES.md` : licences des repos externes et ce qu'on peut en faire.

## 2. Contexte

- Le produit est un employé numérique qui prépare des brouillons de courriers et de pièces pour des avocats.
- Il travaille côté employeur uniquement, jamais côté salarié.
- Il ne sort rien du poste sans pseudonymisation préalable.
- Il ne envoie ni ne supprime jamais rien : il produit des brouillons, validés par l'avocat.
- Le registre des noms vient du profil du dossier, jamais du code.
- Le cabinet fictif sert à tout tester avant le cabinet réel.

## 3. État au 23 novembre 2026

- Pseudonymisation, pipeline bout en bout avec un agent (courrier CPH), détecteur Presidio optionnel.
- Harnais d'évaluation avec un jeu de contrôle réservé et des scores de référence commités.
- Tests : `python3 -m pytest` doit donner 26 réussis et 1 ignoré.
- Aucun déploiement en cours. Ne rien déployer sans accord explicite d'Arthus et de l'associé.

## 4. Reprise

```bash
git clone https://github.com/DEDVPIMMOS/ajl.git
cd ajl
python3 -m pip install --break-system-packages pytest
python3 -m pytest
python3 evaluation/harnais.py --cas 50
```

## 5. Ce que tu ne fais pas

- Ne publie pas `CLAUDE.md` : il n'est pas validé.
- N'intègre aucun repo sans vérifier son fichier LICENSE et l'avoir consigné dans `references/REFERENCES.md`.
- N'utilise pas PISTE sans code d'organisation.
- N'ajoute aucun contenu de négociation ou de discussion entre associés dans le dépôt.

## 6. Ta première tâche

1. Confirme l'état : clone, tests, harnais.
2. Lis `docs/plan_complet.md` section E et propose le plan de la journée.
3. Attends la validation avant de modifier du code.

---
