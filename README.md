# AJL — employé numérique pour cabinets d'avocats

Un environnement d'agents qui exécute les tâches répétitives d'un avocat (courriers, pièces, bordereaux, rappels, archivage), sur son propre système, sans que les données de clients quittent le périmètre du cabinet.

## Principes

1. **Aucune donnée réelle avant autorisation.** Le développement se fait sur un cabinet fictif.
2. **Le modèle ne reçoit que du texte pseudonymisé.** Les noms sont remplacés par des marqueurs avant tout appel externe, puis réinsérés localement.
3. **Aucun envoi automatique.** L'outil crée des brouillons. L'avocat relit et envoie.
4. **Un cœur commun, des adaptateurs par source.** Brancher un cabinet revient à changer la configuration des adaptateurs.
5. **Traçabilité.** Chaque action est journalisée, sans contenu client dans les journaux.

## Structure

| Dossier | Contenu |
|---|---|
| `docs/` | Architecture, décisions, sécurité |
| `references/` | Projets open source étudiés, avec licence et ce qu'on en retient |
| `cabinet-fictif/` | Données fictives : avocats, dossiers, e-mails, tâches |
| `src/ajl/coeur/` | Pseudonymisation, réinsertion, pipeline |
| `src/ajl/adaptateurs/` | Sources et destinations : Outlook, dossiers locaux |
| `src/ajl/agents/` | Un module par tâche répétitive |
| `src/ajl/profil/` | Installation de l'avocat : questionnaire, profil |
| `tests/` | Tests : pseudonymisation, absence d'envoi, isolation |
| `deploiement/` | Hébergement et mise en production |

## Démarrage

Voir `docs/architecture.md`. Les commandes se lancent une à une.

## Licence

À définir avant toute diffusion. Aucun code externe n'est copié sans vérification de sa licence (voir `references/REFERENCES.md`).
