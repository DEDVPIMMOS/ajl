# Déploiement

Étape 1 (prototype) : tout tourne en local, avec PostgreSQL via `docker-compose.yml`.

Étape 2 (service) : conteneur de l'agent sur un hébergeur UE, base managée, secrets hors du dépôt.
Hébergeur à choisir selon les exigences du cabinet pilote (voir `docs/securite.md`).

Ne rien déployer avec des données réelles avant l'accord écrit et l'avis déontologique.
