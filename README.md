# FITAI — Your intelligent fitness companion

Plateforme web SaaS de coaching sportif, suivi de progression et accompagnement
nutritionnel personnalisé, avec assistant IA. Projet de soutenance académique.

> ⚠️ FITAI fournit des **estimations** (calories, macros, etc.) et **n'est pas un
> dispositif médical**. Les résultats ne remplacent pas l'avis d'un professionnel de santé.

## Stack

- **Frontend** : React 18 + TypeScript + Tailwind CSS + React Router + TanStack Query + Recharts
- **Backend** : Django 5 + Django REST Framework + JWT (SimpleJWT)
- **Base de données** : PostgreSQL 16
- **Cache / async** : Redis + Celery
- **IA** : OpenAI (GPT + Vision), isolé dans `AIService` (fournisseur `mock` par défaut)
- **Infra** : Docker + Docker Compose

## Démarrage rapide (Docker — recommandé)

```bash
# 1. Copier les variables d'environnement
cp .env.example .env

# 2. Lancer toute la stack (db, redis, backend, celery, frontend)
docker compose up --build

# 3. (dans un autre terminal) données de démo + admin local
docker compose exec backend python manage.py seed_demo
```

- Frontend : http://localhost:5173
- API : http://localhost:8000/api/
- Documentation API (Swagger) : http://localhost:8000/api/docs/
- Admin Django : http://localhost:8000/django-admin/
- Admin de démo : `admin@fitai.local` / `admin12345` (local uniquement)

## Démarrage sans Docker

### Backend
```bash
cd backend
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements/dev.txt
export DJANGO_SETTINGS_MODULE=config.settings.development
python manage.py migrate
python manage.py seed_demo
python manage.py runserver
```
> Nécessite un PostgreSQL local (ou adapter `.env`). Pour les tests, `config.settings.test` utilise SQLite.

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Structure

```
fitai/
├── backend/          # Django + DRF (apps modulaires dans backend/apps/)
├── frontend/         # React + TypeScript (Vite)
├── docker/           # Dockerfiles + entrypoints + nginx
├── docs/             # Documentation & cahier des charges
└── docker-compose.yml
```

## Configuration de l'IA

Par défaut `AI_PROVIDER=mock` : l'assistant et l'analyse de repas fonctionnent en
mode démonstration, sans clé API. Pour activer OpenAI :

```env
AI_PROVIDER=openai
OPENAI_API_KEY=sk-...
```

La clé reste **exclusivement côté serveur** — le frontend appelle `/api/ai/...`.

## Avancement (phases)

| Phase | Contenu | État |
|------|---------|------|
| 1 | Architecture & schéma BDD | ✅ |
| 2 | Scaffold + base de données (modèles + migrations) | ✅ |
| 3–4 | Backend core + Authentification (JWT, email, reset, RBAC) | ✅ |
| 5–6 | Onboarding + Dashboard (graphiques) | ✅ |
| 7–9 | Exercices, programmes personnalisés, séances | ✅ |
| 10 | Nutrition (aliments, repas, macros, analyse photo) | ✅ |
| 11 | Suivi de progression (poids, mensurations) | ✅ |
| 12–13 | Assistant IA + analyse de repas (OpenAI, isolé) | ✅ |
| 14 | Notifications + recommandations | ✅ |
| 15 | Back office administrateur | ✅ |
| 16–17 | Sécurité + tests (10 tests backend) | ✅ |
| 18–20 | Optimisation, documentation, déploiement | ✅ |

Toutes les fonctionnalités passent par l'API REST et sont persistées en base.

## Tests

```bash
cd backend && pytest        # backend
cd frontend && npm test     # frontend
```
