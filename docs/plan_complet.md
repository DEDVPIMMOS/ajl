# Plan complet AJL — de l'état actuel au cabinet réel

Document de pilotage. Il est mis à jour à chaque livraison. Dépôt propriétaire : compte GitHub
`DEDVPIMMOS` (associé). Toute reprise se fait depuis ce dépôt, sur n'importe quel compte Claude
qui y a accès.

## A. Repos de référence : ce qu'on en fait

### A1. Licence permissive, utilisables (MIT, Apache 2.0, BSD-3)

| Repo | Licence | Ce qu'on en prend | Phase |
|---|---|---|---|
| rag-copropriete | MIT | Méthode d'évaluation, jeu de contrôle | 1.3 (fait) |
| Document-Creation | Apache 2.0 | Validation des marqueurs dans les gabarits | 1.4 |
| legal-skills-france | MIT | Propagation d'une entité dans tout le document ; format des agents | 1.4 |
| privaite | BSD-3 | Détection noms et lieux ; remplacement avant envoi | 1.1 (comparaison Presidio) |
| OpenPipe/pii-redaction | MIT | Mode étiquetage et mode caviardage | 1.1 |
| Trazomo-Synthetic-Data | MIT | Organisation des données fictives | 1.4 |
| dila-sync | MIT | Synchronisation DILA | 2.2 |
| lebanese-legislation | MIT | Contrôles de provenance au build (dépôt lourd, ne pas cloner en entier) | 2.2 |
| fr-eli-mcp | Apache 2.0 | Légifrance via PISTE, citations vérifiables | 3 (après code d'organisation) |
| librejustice | Apache 2.0 | Moteur de recherche juridique, API et MCP | 3 |
| els-rd/anonymisation | Apache 2.0 | NER français pour décisions de justice (dépôt de 2020) | 1.1 |
| etalab-ia/pseudo_api | MIT | API de pseudonymisation de l'État, pour comparer | 1.1 |
| judicex (JustVugg) | Apache 2.0 | Réponses qui échouent plutôt que d'inventer ; MCP ; Ollama | 3 |
| justicelibre (Dahliyaal) | MIT | Index SQLite des codes et décisions | 2.2 |

### A2. Sans licence, lecture seule

`create_fake_data`, `Outlook-Graph-API-Integration`, `actia-frugal-rag`, `francoisplancke/code`.
On lit l'architecture, on ne reprend aucun code. `LawCodex/fr` : données LEGI sous Licence
Ouverte 2.0, code à ne pas copier.

### A3. Pas retenus

- `mazzasaverio/pseudonymize` : introuvable.
- Projets qui envoient les données vers des API américaines sans cadre : hors périmètre.

## B. Recherche de nouvelles ressources (à faire chaque semaine)

Pistes trouvées le 23 novembre 2026, non encore vérifiées :
- Un NER de l'État (Etalab) et un modèle français pour les décisions de justice : les deux
  sont à comparer avec Presidio sur le harnais.
- Des bibliothèques PDF permissives : pypdf (BSD-3) pour remplacer PyMuPDF (AGPL) si
  la licence bloque. Le tampon et la numérotation restent à prototyper avec pypdf.
- Un moteur d'index LEGI et Judilibre en Rust (dépôt Meilisearch) : à évaluer pour la recherche.
- Une référence de RAG juridique français ouvert (Harvard, COLD) : à lire, pas encore à intégrer.

Règle : avant intégration, cloner le dépôt, lire le fichier LICENSE, consigner dans `references/REFERENCES.md`.

## C. Phases et jalons

### Phase 1 — Harnais et agents sur le cabinet fictif (en cours)
- 1.1 Comparer Presidio, privaite et etalab/pseudo_api sur le harnais (détection de noms).
- 1.2 Fait : pipeline bout en bout, un agent.
- 1.3 Fait : harnais, jeu de contrôle réservé, références commitées.
- 1.4 Agents de la liste d'Olivia, chacun noté : `courrier_confrere`, `tampon_numerotation`,
  `renommage_pieces`, `bordereau`, `dates_agenda` (J-30, J-7, J-1), `archivage`.
- Critère de sortie : 100 % des contrôles sur 1 000 cas, sans fuite.

### Phase 2 — Corpus juridique
- 2.1 Code d'organisation PISTE : à obtenir par le compte associé. Tant qu'il manque, les codes
  viennent de LawCodex (Licence Ouverte) et des jeux DILA téléchargés sur le Mac.
- 2.2 Import LEGI et décisions en local (dila-sync, justicelibre comme référence).
- 2.3 Recherche par mots-clés et citation sur le corpus local, avec harnais de rappel.

### Phase 3 — Modèle local et recherche augmentée
- 3.1 Ollama + Qwen 2.5 7B derrière l'interface agent, texte pseudonymisé seulement.
- 3.2 Réponses qui citent leur source, ou refusent (principe de judicex). Mesure sur le harnais.
- 3.3 Décision fine-tuning : seulement si l'écart mesuré le justifie.

### Phase 4 — Cabinet réel
- 4.1 Revue juridique : secret professionnel, RIN art. 4, licences (AGPL de PyMuPDF si gardé).
- 4.2 Accès OneDrive local via Apitel, périmètre strict Mehdi et Olivia.
- 4.3 Pilote de lecture seule avec Olivia, sur ses dossiers.
- 4.4 Écriture de brouillons seulement, après validation juridique.

## D. Déploiement (en pause, à reprendre sur décision)

Aucun déploiement n'est lancé. Ordre prévu : exécution locale sur le Mac sur le cabinet fictif ;
n8n local sans envoi ; OneDrive via Apitel ; pilote lecture seule ; brouillons après validation.
Pré-requis avant OneDrive : accord Apitel, validation juridique, périmètre écrit.

## E. Semaine du 30 novembre 2026

Voir `docs/passation.md`, section 6. Ajouts de ce plan :
- Mardi : `etalab-ia/pseudo_api` et `els-rd/anonymisation` clonés et comparés sur le harnais.
- Jeudi : `judicex` lu pour le principe « répondre ou refuser ».

## F. Décisions en attente (associé + Arthus)

- Accès de l'associé au code PISTE (nécessite son code d'organisation).
- Modèle : local (Ollama) ou API européenne.
- Cadre juridique et capital avant le 13 décembre 2026.
- Phrase de `CLAUDE.md` sur les programmes de l'associé : reformulation avant toute publication.
