# FITAI — Guide de déploiement

## Développement (Docker)
```bash
cp .env.example .env
docker compose up --build
docker compose exec backend python manage.py seed_demo
```
Frontend : http://localhost:5173 · API : http://localhost:8000/api/ · Swagger : `/api/docs/`.

## Variables d'environnement
Voir `.env.example`. Points clés :
- `DJANGO_SECRET_KEY` : chaîne aléatoire longue (obligatoire en prod).
- `DJANGO_SETTINGS_MODULE` : `config.settings.development` ou `config.settings.production`.
- `POSTGRES_*` : connexion base.
- `REDIS_URL`, `CELERY_*` : cache et tâches asynchrones.
- `AI_PROVIDER` (`mock`/`openai`) + `OPENAI_API_KEY` : IA (clé côté serveur uniquement).
- `CORS_ALLOWED_ORIGINS` : origines autorisées.

## Production (principes)
1. `DJANGO_DEBUG=False`, `DJANGO_SETTINGS_MODULE=config.settings.production`.
2. Servir via Gunicorn (WSGI) derrière Nginx (reverse proxy + fichiers statiques + limites d'upload).
3. `python manage.py collectstatic` (WhiteNoise sert les statiques).
4. HTTPS obligatoire (HSTS activé), cookies sécurisés.
5. Base PostgreSQL managée + sauvegardes régulières.
6. Redis pour cache/broker ; workers Celery pour emails/IA/notifications.
7. Secrets fournis par l'orchestrateur (jamais commités).

## Migrations & données
```bash
docker compose exec backend python manage.py migrate
docker compose exec backend python manage.py createsuperuser
```

## Tests
```bash
docker compose exec backend pytest
```
