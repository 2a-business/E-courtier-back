[![Backend CI](https://github.com/2a-business/E-courtier-back/actions/workflows/backend-ci.yml/badge.svg)](https://github.com/2a-business/E-courtier-back/actions/workflows/backend-ci.yml) 
# E-Courtier — Backend

API REST de la plateforme E-Courtier, développée avec Python, Django et Django REST Framework.

## 1. Prérequis

- Python 3.12 ou version compatible avec les dépendances verrouillées du projet.
- pip et `venv`.
- Git.
- PostgreSQL pour un environnement local persistant (les tests utilisent SQLite en mémoire par défaut si `TEST_DATABASE_URL` n'est pas défini).

## 2. Installation locale

Depuis la racine du dépôt :

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements-dev.txt
```

`requirements-dev.txt` installe les dépendances d'exécution ainsi que pytest, pytest-django, pytest-cov et factory-boy.

## 3. Configuration

Le backend charge un fichier `.env` facultatif à la racine. Les paramètres sensibles doivent être fournis par variables d'environnement et ne doivent jamais être commités.

Paramètres principaux :

| Variable | Rôle |
|---|---|
| `DJANGO_SETTINGS_MODULE` | Module de configuration Django, par exemple `config.settings.dev` |
| `DJANGO_ENV` | Environnement (`development` ou `production`) |
| `DJANGO_SECRET_KEY` | Clé secrète Django ; obligatoire en production |
| `DJANGO_ALLOWED_HOSTS` | Hôtes autorisés, séparés par des virgules |
| `DATABASE_URL` | URL de connexion PostgreSQL |
| `CORS_ALLOWED_ORIGINS` | Origines frontend autorisées |
| `CSRF_TRUSTED_ORIGINS` | Origines CSRF de confiance |
| `FRONTEND_URL` | URL du frontend |
| `LLM_PROVIDER`, `LLM_API_KEY` | Configuration du fournisseur IA, selon l'environnement |
| `WAVE_PAYMENT_LINK`, `WAVE_DOSSIER_FEE_LINK` | Liens Wave configurés côté serveur, si utilisés |
| `EMAIL_HOST`, `EMAIL_PORT`, `EMAIL_HOST_USER`, `EMAIL_HOST_PASSWORD` | Configuration SMTP, si l'envoi d'e-mails est activé |

Pour le développement local, utiliser `config.settings.dev`. Ne jamais utiliser la configuration de développement en production. La configuration de production impose HTTPS, une clé secrète robuste, des hôtes/origines explicites et désactive la simulation de paiement.

Exemple minimal de démarrage local sans PostgreSQL configuré :

```bash
export DJANGO_SETTINGS_MODULE=config.settings.dev
```

La configuration de développement fournit une base locale par défaut `ecourtier` sur `localhost:5432`. Adapter `DATABASE_URL` à votre PostgreSQL local si nécessaire.

## 4. Base de données

Appliquer les migrations :

```bash
python manage.py migrate
```

Créer un compte administrateur :

```bash
python manage.py createsuperuser
```

Les commandes de gestion de démonstration doivent être consultées et utilisées uniquement selon leur documentation et les garde-fous du projet. Ne pas lancer de commande de peuplement sur une base de production sans validation.

## 5. Lancer le serveur

```bash
python manage.py runserver 8000
```

L'API est alors disponible localement sous `/api/v1/`.

Routes techniques :

- `GET /health/` : contrôle de disponibilité simple.
- `GET /health/ready/` : vérifie la disponibilité de la base et l'état des migrations.
- `/django-admin/` : interface d'administration Django.

## 6. Documentation de l'API

La documentation OpenAPI/Swagger est exposée par le backend :

- Schéma OpenAPI : `/api/v1/schema/`
- Interface Swagger : `/api/v1/docs/`

Sur une instance locale : `http://127.0.0.1:8000/api/v1/docs/`.

## 7. Principaux domaines de l'API

Les routes sont regroupées sous `/api/v1/` :

| Préfixe | Domaine |
|---|---|
| `auth/` | Authentification et comptes |
| `listings/` | Annonces immobilières |
| `amenities/` | Équipements |
| `search/` | Recherche |
| `verification/` | Vérification |
| `assistant/` | Assistant intelligent |
| `visits/` | Visites |
| `applications/` | Dossiers/candidatures locatives |
| `transactions/` | Transactions et paiements |
| `contracts/` | Contrats |
| `reviews/` | Évaluations |
| `reports/` | Signalements et modération |
| `notifications/` | Notifications |
| `admin/` | Opérations d'administration de l'API |

Consulter Swagger pour les méthodes HTTP, paramètres, schémas de requête/réponse et exigences d'authentification exacts.

## 8. Tests automatisés

Lancer les tests :

```bash
pytest
```

Lancer les tests avec couverture :

```bash
pytest --cov=apps --cov-report=term-missing --cov-report=html
```

La configuration `.coveragerc` présente à la racine du dépôt permet d'exclure les tests et les migrations du calcul de couverture.


Puis lancer :

```bash
pytest --cov=apps --cov-config=.coveragerc --cov-report=term-missing --cov-report=html
```

Le rapport HTML est généré dans `htmlcov/` et peut être ouvert avec :

```bash
xdg-open htmlcov/index.html
```

Résultats observés lors de l'audit de l'archive fournie : **241 tests réussis, 1 ignoré**, et **91 % de couverture** avec la configuration ci-dessus. Ces chiffres correspondent à cette exécution et peuvent varier après modification du code ou de l'environnement.

## 9. Déploiement

Le dépôt contient un `Procfile` qui démarre Gunicorn :

```bash
gunicorn config.wsgi:application --config gunicorn.conf.py
```

Le déploiement Railway doit fournir les variables de production, une base PostgreSQL, les origines frontend HTTPS et le stockage persistant/configuré pour les médias. Les secrets ne doivent jamais figurer dans le dépôt.

## 10. Sécurité et bonnes pratiques

- Ne jamais publier `.env`, clés API, mots de passe ou URL de base contenant des identifiants.
- Ne jamais utiliser une base de production pour exécuter les tests.
- Les tests Django utilisent `config.settings.test` (SQLite en mémoire par défaut). Si `TEST_DATABASE_URL` est fourni, respecter les garde-fous du projet : les tests peuvent créer puis supprimer une base de test.
- La simulation de paiement est réservée au développement/test ; elle doit être désactivée en production.
- Les justificatifs privés ne doivent pas être exposés via une URL publique.
