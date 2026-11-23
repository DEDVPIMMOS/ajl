# Architecture

## Flux

```
Messagerie / dossiers du cabinet (local ou tenant du cabinet)
   │  lecture seule, boîte désignée
   ▼
Adaptateur source  →  Pseudonymisation (local)
   ▼
Agent (service UE, sans identifiants de la messagerie)
   ▼
Réinsertion (local)  →  Adaptateur destination  →  Brouillon uniquement
```

## Règles de sécurité

- L'agent n'a aucun identifiant de la messagerie.
- L'adaptateur destination ne peut ni envoyer ni supprimer.
- Les journaux ne contiennent aucun contenu client.
- Le cabinet fictif est la seule source pendant le développement.

## Couches

- **Cœur commun** : pseudonymisation, réinsertion, pipeline, journal.
- **Agents** : une tâche par module, configurés par le profil de l'avocat.
- **Profil** : modèles, formules, règles de style, réponses au questionnaire.
- **Adaptateurs** : Outlook, dossiers locaux, puis autres sources.
