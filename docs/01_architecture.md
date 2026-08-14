# FITAI — Phase 1 : Architecture & Structure du projet

> **FITAI** — *"Your intelligent fitness companion"*
> Plateforme web SaaS de coaching sportif, suivi de progression et accompagnement nutritionnel personnalisé.
>
> Document d'architecture — **à valider avant de passer à la Phase 2 (scaffold + base de données).**
>
> ⚠️ FITAI n'est **pas un dispositif médical**. Tous les calculs (calories, macros, etc.) sont des **estimations** et ne remplacent pas l'avis d'un professionnel de santé.

---

## 1. Principes directeurs

L'architecture repose sur 6 principes qui seront défendables en soutenance :

1. **Séparation stricte des responsabilités** — Frontend (présentation) ↔ API REST (contrat) ↔ Services métier (logique) ↔ ORM/BDD (persistance). Aucune logique métier dans les vues ni dans le frontend.
2. **Backend = source de vérité unique** — Toute donnée utilisateur est persistée en PostgreSQL. Le frontend n'invente aucune donnée et ne contient **aucun secret**.
3. **Services métier isolés** — La logique (calculs fitness, génération de programme, IA) vit dans des classes `Service` réutilisables, testables indépendamment des vues Django.
4. **IA pluggable** — Toute interaction IA passe par un `AIService` backend. Le fournisseur (OpenAI aujourd'hui) est encapsulé derrière une interface abstraite → on peut changer de fournisseur en modifiant **un seul fichier**.
5. **Sécurité par défaut** — Routes privées protégées, JWT, validation double (front + back), variables d'environnement pour les secrets, RGPD intégré dès la conception.
6. **Modulaire & scalable** — Découpage en apps Django et en modules React cohérents, composants réutilisables, zéro code dupliqué, pagination/cache prévus dès le départ.

---

## 2. Architecture globale (vue en couches)

```
┌──────────────────────────────────────────────────────────────────┐
│                         NAVIGATEUR (client)                        │
│  React + TypeScript + Tailwind — SPA (Front Office + Back Office)   │
│  React Router · State (Context/Zustand) · Axios · Recharts         │
└───────────────────────────────┬──────────────────────────────────┘
                                 │  HTTPS · JSON · JWT (Bearer)
                                 ▼
┌──────────────────────────────────────────────────────────────────┐
│                    API REST — Django REST Framework                │
│  Auth (JWT) · Serializers · ViewSets · Permissions · Throttling    │
│  Documentation OpenAPI/Swagger (drf-spectacular)                   │
└───────────────────────────────┬──────────────────────────────────┘
                                 │  appels internes
                                 ▼
┌──────────────────────────────────────────────────────────────────┐
│                        SERVICES MÉTIER (Python)                    │
│  AuthService · FitnessCalculator · ProgramGeneratorService         │
│  WorkoutService · NutritionService · ProgressService               │
│  RecommendationService · NotificationService · AIService           │
└───────────────┬───────────────────────────────┬──────────────────┘
                │ ORM Django                      │ HTTP (clé serveur)
                ▼                                 ▼
┌──────────────────────────────┐   ┌──────────────────────────────┐
│      PostgreSQL (données)     │   │   AI PROVIDER (OpenAI API)    │
│  Relationnel, normalisé, index│   │  GPT (chat) · Vision (photos) │
└──────────────────────────────┘   └──────────────────────────────┘

Services transverses : Redis (cache + throttling + broker), Celery
(tâches asynchrones : emails, analyse d'images, notifications), stockage
média (fichiers uploadés), système de logs.
```

**Isolation de l'IA (zoom) :**

```
ViewSet DRF  →  AIService (interface)  →  OpenAIProvider (implémentation)  →  OpenAI API
                      ▲
                      └── MockAIProvider (tests / démo hors-ligne)
```

La clé API OpenAI vit **uniquement** côté serveur, dans une variable d'environnement. Le frontend ne la voit jamais : il appelle `/api/ai/chat/`, le backend relaie.

---

## 3. Stack technique & justification des choix

| Couche | Technologie | Pourquoi ce choix |
|---|---|---|
| **Frontend** | React 18 + TypeScript | Écosystème mature, composants réutilisables, typage fort = moins de bugs, idéal pour un SPA riche. |
| **Styling** | Tailwind CSS | Design system cohérent et rapide, responsive mobile-first natif, pas de CSS mort. |
| **Routing** | React Router v6 | Standard, routes imbriquées + routes protégées (guards). |
| **State** | Context API + Zustand + TanStack Query | Context/Zustand pour l'état global léger (auth, thème) ; TanStack Query pour le cache des données serveur (fetch, invalidation, loading/error gérés). |
| **Graphiques** | Recharts | Déclaratif, compatible React, léger, suffisant pour poids/calories/progression. |
| **Backend** | Python 3.12 + Django 5 + DRF | Framework batteries-included, ORM puissant, admin intégré, DRF = API REST propre et documentée. |
| **Auth** | JWT via `djangorestframework-simplejwt` | Stateless, adapté SPA, access + refresh tokens. |
| **BDD** | PostgreSQL 16 | Relationnel robuste, contraintes d'intégrité, index avancés, JSONB pour les champs flexibles. |
| **Cache / files** | Redis | Cache API, rate limiting, broker Celery. |
| **Tâches async** | Celery | Envoi d'emails, analyse d'images IA, notifications sans bloquer la requête. |
| **IA** | OpenAI (GPT + Vision) via `AIService` | Chat conversationnel + analyse de photos de repas. Encapsulé, remplaçable. |
| **Docs API** | drf-spectacular (OpenAPI/Swagger) | Documentation auto-générée de toutes les routes. |
| **Infra** | Docker + Docker Compose | Environnement reproductible, séparation dev/prod, un seul `docker compose up`. |
| **Tests** | pytest + pytest-django (back), Vitest + Testing Library (front) | Tests unitaires, API, composants. |

---

## 4. Structure du projet (racine)

```
fitai/
├── backend/                  # Projet Django + DRF
├── frontend/                 # Application React + TypeScript
├── docker/                   # Dockerfiles & configs (nginx, entrypoints)
├── docs/                     # Documentation + Cahier des charges
├── docker-compose.yml        # Orchestration dev (db, redis, backend, frontend, celery)
├── docker-compose.prod.yml   # Surcharge production
├── .env.example              # Modèle de variables d'environnement (jamais de vrai secret)
├── .gitignore
└── README.md
```

### 4.1 Backend — `backend/` (apps Django modulaires)

Chaque domaine métier = une **app Django** autonome (models, serializers, views, services, permissions, tests). C'est le cœur de la modularité.

```
backend/
├── manage.py
├── requirements/
│   ├── base.txt · dev.txt · prod.txt
├── config/                       # "Projet" Django (settings, urls, wsgi/asgi)
│   ├── settings/
│   │   ├── base.py               # commun
│   │   ├── development.py        # DEBUG, CORS large, console emails
│   │   ├── production.py         # HTTPS, HSTS, secrets env, logs
│   │   └── test.py
│   ├── urls.py                   # routeur racine /api/...
│   ├── celery.py
│   ├── asgi.py · wsgi.py
├── core/                         # Briques partagées
│   ├── models.py                 # TimeStampedModel, UUIDModel (base abstraite)
│   ├── permissions.py            # IsOwner, IsAdminRole, HasPermission...
│   ├── pagination.py · exceptions.py · responses.py
│   ├── services/
│   │   └── fitness_calculator.py # IMC, MB (Mifflin-St Jeor), DEJ, macros
│   └── utils/                    # validators, helpers
├── apps/
│   ├── accounts/                 # User custom, JWT, register/login, email verif, reset
│   │   ├── models.py             # User (AbstractUser étendu)
│   │   ├── serializers.py · views.py · urls.py
│   │   ├── services.py           # AuthService, EmailVerificationService
│   │   ├── permissions.py · tests/
│   ├── profiles/                 # UserProfile, FitnessGoal, onboarding
│   │   └── services.py           # OnboardingService
│   ├── exercises/                # Exercise, MuscleGroup, Equipment, Category
│   ├── workouts/                 # Workout, WorkoutExercise, TrainingProgram,
│   │   │                         #   WorkoutSession, WorkoutPerformance
│   │   └── services.py           # WorkoutService, ProgramGeneratorService
│   ├── nutrition/                # Food, Meal, MealItem, NutritionGoal
│   │   └── services.py           # NutritionService, MealPhotoAnalysisService
│   ├── progress/                 # ProgressRecord, BodyMeasurement, ProgressPhoto
│   │   └── services.py           # ProgressService
│   ├── ai/                       # AIConversation, AIMessage + couche IA
│   │   ├── services/
│   │   │   ├── base.py           # AIProvider (interface abstraite)
│   │   │   ├── openai_provider.py
│   │   │   ├── mock_provider.py  # démo/tests hors-ligne
│   │   │   └── ai_service.py     # façade utilisée par les vues
│   ├── recommendations/          # Recommendation + RecommendationService
│   ├── notifications/            # Notification + NotificationService (in-app + email)
│   ├── favorites/                # Favorite (générique : exercice/séance/programme/recette)
│   ├── content/                  # Article, Category (mini-CMS)
│   └── administration/           # Role, Permission, ActivityLog, dashboards admin
├── media/                        # fichiers uploadés (dev) — photos repas/progression
├── static/
└── logs/
```

**Pourquoi ce découpage ?** Une app = un domaine = une équipe possible. On peut tester `workouts` sans toucher `nutrition`. La logique lourde n'est jamais dans `views.py` (qui reste mince) mais dans `services.py`, ce qui la rend réutilisable (ex. `FitnessCalculator` sert au dashboard, à l'onboarding et à l'IA).

### 4.2 Frontend — `frontend/` (React + TypeScript)

```
frontend/
├── index.html · package.json · tsconfig.json
├── vite.config.ts · tailwind.config.js
└── src/
    ├── main.tsx · App.tsx
    ├── router/                   # routes publiques / privées / admin + guards
    │   ├── AppRouter.tsx
    │   ├── ProtectedRoute.tsx · AdminRoute.tsx
    ├── api/                      # couche d'accès HTTP (1 fichier par domaine)
    │   ├── client.ts             # instance Axios + intercepteurs JWT (refresh auto)
    │   ├── auth.api.ts · profile.api.ts · workouts.api.ts
    │   ├── nutrition.api.ts · progress.api.ts · ai.api.ts ...
    ├── types/                    # interfaces TypeScript (miroir des serializers)
    │   ├── user.ts · workout.ts · nutrition.ts · progress.ts ...
    ├── store/                    # état global (auth, ui, onboarding)
    ├── hooks/                    # useAuth, useWorkout, useDebounce, useMediaQuery...
    ├── services/                 # logique front (calculs d'affichage, formatage)
    ├── components/
    │   ├── ui/                   # design system : Button, Card, Badge, ProgressBar,
    │   │                         #   Modal, Input, Toast, Skeleton, EmptyState...
    │   ├── charts/               # WeightChart, CaloriesChart, ProgressChart...
    │   ├── layout/               # AppShell, Sidebar, Topbar, Footer
    │   └── features/             # composants métier par domaine
    ├── pages/
    │   ├── public/               # Landing, Features, About, Pricing, FAQ, Contact, Login, Register
    │   ├── app/                  # Onboarding, Dashboard, MyWorkout, ActiveWorkout,
    │   │                         #   ExerciseLibrary, Nutrition, MealAnalysis, Progress,
    │   │                         #   Statistics, AICoach, Notifications, Favorites, Profile, Settings
    │   └── admin/                # Dashboard, Users, Exercises, Programs, Foods, Articles,
    │                             #   Roles, Permissions, ActivityLogs, Settings...
    ├── layouts/                  # PublicLayout, AppLayout, AdminLayout
    ├── styles/                   # tokens Tailwind, thème (palette FITAI)
    └── utils/                    # constantes, formatters, validators (Zod)
```

**Miroir front/back** : chaque `types/*.ts` correspond à un serializer DRF, et chaque `api/*.api.ts` mappe des endpoints. Le contrat API est ainsi typé de bout en bout.

### 4.3 Infra — `docker/`

```
docker/
├── backend.Dockerfile
├── frontend.Dockerfile        # build Vite → servi par nginx en prod
├── nginx/                     # reverse proxy + fichiers statiques + limites upload
└── entrypoints/               # migrations auto, collectstatic, wait-for-db
```

`docker-compose.yml` orchestre 6 services en dev : **db** (PostgreSQL), **redis**, **backend** (Django), **celery** + **celery-beat**, **frontend** (Vite dev server). Un seul `docker compose up` et tout tourne.

---

## 5. Schéma de la base de données (PostgreSQL, normalisé)

### 5.1 Vue d'ensemble des groupes d'entités

| Groupe | Entités |
|---|---|
| **Comptes & rôles** | `User`, `Role`, `Permission`, `RolePermission`, `ActivityLog` |
| **Profil** | `UserProfile`, `FitnessGoal`, `NutritionGoal` |
| **Catalogue entraînement** | `MuscleGroup`, `Equipment`, `Category`, `Exercise`, `Exercise↔MuscleGroup`, `Exercise↔Equipment` |
| **Programmes & séances** | `TrainingProgram`, `Workout`, `WorkoutExercise`, `WorkoutSession`, `WorkoutPerformance` |
| **Nutrition** | `Food`, `Meal`, `MealItem` |
| **Progression** | `ProgressRecord`, `BodyMeasurement`, `ProgressPhoto` |
| **IA & reco** | `AIConversation`, `AIMessage`, `Recommendation` |
| **Engagement** | `Notification`, `Favorite` |
| **CMS** | `Article` (+ `Category` partagée) |

Convention commune : chaque table possède `id` (UUID), `created_at`, `updated_at`. Les clés étrangères vers `User` sont en `ON DELETE CASCADE` pour les données personnelles (RGPD : suppression du compte = suppression des données).

### 5.2 Détail des tables principales

**Comptes & permissions**

- **User** — `email` (unique, login), `password` (hashé PBKDF2/Argon2), `first_name`, `last_name`, `is_active`, `is_staff`, `is_email_verified`, `date_joined`, `last_login`, `role` (FK → Role, nullable pour les users standards). *Index : email.*
- **Role** — `name` (Super Admin, Admin, Content Manager, Support), `description`.
- **Permission** — `code` (ex. `exercises.create`), `label`, `module`.
- **RolePermission** — table de liaison `role` ↔ `permission` (N-N).
- **ActivityLog** — `user` (FK), `action`, `entity_type`, `entity_id`, `metadata` (JSONB), `ip_address`, `created_at`. *Journal d'audit admin.*

**Profil & objectifs**

- **UserProfile** — `user` (O2O), `age`/`birth_date`, `gender`, `height_cm`, `weight_kg` (courant), `activity_level`, `fitness_level` (débutant/intermédiaire/avancé), `sessions_per_week`, `session_duration_min`, `available_equipment` (M2M → Equipment), `sport_preferences` (JSONB), `constraints` (exercices à éviter, JSONB), `onboarding_completed` (bool). *Généré à la fin de l'onboarding.*
- **FitnessGoal** — `user` (FK), `goal_type` (perdre/maintenir/prendre du poids, masse, force, endurance, condition physique), `target_weight_kg` (nullable), `is_active`, `start_date`.
- **NutritionGoal** — `user` (FK), `daily_calories` (estimation), `protein_g`, `carbs_g`, `fat_g`, `computed_from` (méthode de calcul), `is_active`. *Valeurs = estimations.*

**Catalogue d'entraînement**

- **MuscleGroup** — `name`, `slug`, `body_region`.
- **Equipment** — `name`, `slug`, `icon`. (Aucun matériel, haltères, barre, banc, machines, élastiques, complet.)
- **Category** — `name`, `slug`, `type` (exercise / article — catégorie partagée CMS + exercices).
- **Exercise** — `name`, `slug`, `description`, `instructions` (texte riche), `level`, `default_sets`, `default_reps`, `default_duration_s`, `default_rest_s`, `video_url`, `image`, `safety_tips`, `is_active`. Relations : M2M `muscle_groups`, M2M `equipment`, FK `category`. *Index : slug, level.*

**Programmes & séances**

- **TrainingProgram** — `name`, `description`, `goal_type`, `level`, `duration_weeks`, `sessions_per_week`, `is_published`, `is_public`, `created_by` (FK admin, nullable), `owner` (FK User, nullable = programme généré perso). *Un programme peut être un template admin OU un programme personnalisé généré.*
- **Workout** — `name`, `objective`, `level`, `estimated_duration_min`, `program` (FK, nullable), `order_in_program`. *Une séance.*
- **WorkoutExercise** — table de jonction ordonnée : `workout` (FK), `exercise` (FK), `order`, `sets`, `reps`, `rest_s`, `target_weight` (nullable), `notes`. *Permet de personnaliser un exercice au sein d'une séance.*
- **WorkoutSession** — séance **réalisée** par l'utilisateur : `user` (FK), `workout` (FK), `started_at`, `completed_at`, `status` (planifiée/en cours/terminée), `total_duration_s`, `estimated_calories`, `estimated_volume`, `notes`. *Index : (user, started_at).*
- **WorkoutPerformance** — perf par exercice dans une session : `session` (FK), `workout_exercise` (FK), `set_number`, `reps_done`, `weight_used`, `rest_taken_s`, `is_completed`. *Historique fin des perfs → courbes de progression force.*

**Nutrition**

- **Food** — `name`, `brand` (nullable), `category` (FK), `serving_size_g`, `calories`, `protein_g`, `carbs_g`, `fat_g`, `is_verified`, `created_by` (nullable). *Base d'aliments + ajouts users.*
- **Meal** — `user` (FK), `date`, `meal_type` (petit-déj/déjeuner/dîner/collation), `source` (manuel / analyse photo), `total_calories` (dénormalisé, recalculé), `notes`. *Index : (user, date).*
- **MealItem** — `meal` (FK), `food` (FK), `quantity_g`, `calories`, `protein_g`, `carbs_g`, `fat_g` (snapshot au moment de l'ajout, car un Food peut évoluer).

**Progression**

- **ProgressRecord** — `user` (FK), `date`, `weight_kg`, `notes`. *Point de suivi poids.* Index (user, date).
- **BodyMeasurement** — `user` (FK), `date`, `waist_cm`, `arm_cm`, `chest_cm`, `thigh_cm`, `hip_cm`... (mensurations).
- **ProgressPhoto** — `user` (FK), `date`, `image`, `angle` (face/profil/dos), `visibility` (privé par défaut).

**IA & recommandations**

- **AIConversation** — `user` (FK), `title`, `context_snapshot` (JSONB : données profil autorisées au moment T), `created_at`.
- **AIMessage** — `conversation` (FK), `role` (user/assistant/system), `content`, `tokens` (nullable), `provider` (openai), `created_at`. *Historique du chat.*
- **Recommendation** — `user` (FK), `type` (séance/exercice alternatif/rappel/progression/nutrition/objectif hebdo), `title`, `body`, `payload` (JSONB), `status` (nouvelle/vue/appliquée/rejetée), `generated_at`, `expires_at`.

**Engagement**

- **Notification** — `user` (FK), `type` (séance prévue/rappel/objectif atteint/record/suivi poids/progression/système), `title`, `message`, `is_read`, `channel` (in-app/email), `created_at`, `read_at`. *Préférences de notif stockées dans UserProfile (JSONB).*
- **Favorite** — relation **générique** : `user` (FK), `content_type` + `object_id` (GenericForeignKey → Exercise / Workout / TrainingProgram / Article), `created_at`. *Une seule table pour tous les favoris.*

**CMS**

- **Article** — `title`, `slug`, `excerpt`, `body` (riche), `category` (FK), `cover_image`, `type` (article/conseil/FAQ/éducatif), `status` (brouillon/publié/archivé), `author` (FK admin), `published_at`. *Index : slug, status.*

### 5.3 Relations clés (résumé)

```
User 1─1 UserProfile
User 1─N FitnessGoal / NutritionGoal / Meal / ProgressRecord /
         BodyMeasurement / ProgressPhoto / WorkoutSession /
         Notification / Favorite / Recommendation / AIConversation
TrainingProgram 1─N Workout 1─N WorkoutExercise N─1 Exercise
Exercise N─N MuscleGroup   ·   Exercise N─N Equipment
WorkoutSession 1─N WorkoutPerformance N─1 WorkoutExercise
Meal 1─N MealItem N─1 Food
AIConversation 1─N AIMessage
Role N─N Permission   ·   User N─1 Role
```

**Choix de normalisation notables :**
- `MealItem` et `WorkoutPerformance` stockent un **snapshot** des valeurs (calories, poids) pour rester exacts même si l'aliment/exercice source change plus tard.
- `Favorite` utilise une **GenericForeignKey** → une seule table pour 4 types de favoris (pas de duplication).
- `TrainingProgram` sert à la fois de **template admin** (`owner=null`, `is_public`) et de **programme personnalisé** (`owner=user`) → réutilisation du même modèle.
- `total_calories` sur `Meal` est **dénormalisé** volontairement (recalculé à chaque écriture) pour un dashboard rapide sans agrégation lourde.

---

## 6. Flux applicatifs critiques

**A. Authentification (JWT)**
`Register` → hash mot de passe + envoi email de vérification (Celery) → `Login` renvoie `access` (court) + `refresh` (long) → Axios ajoute `Authorization: Bearer` → à l'expiration, l'intercepteur front rafraîchit via `/api/auth/token/refresh/` de façon transparente.

**B. Onboarding → profil**
12 étapes front → un seul `POST /api/onboarding/` → `OnboardingService` crée `UserProfile` + `FitnessGoal`, appelle `FitnessCalculator` (IMC, MB, DEJ, macros), crée `NutritionGoal`, déclenche `ProgramGeneratorService` → premier programme personnalisé.

**C. Analyse de repas par photo**
`POST /api/food/analyze/` (image, taille limitée, validée) → `MealPhotoAnalysisService` → `AIService.analyze_image()` (OpenAI Vision) → renvoie aliments + portions + macros **estimés** → l'utilisateur **corrige et confirme** → `POST /api/meals/` persiste. *Rien n'est sauvegardé sans confirmation.*

**D. Assistant IA**
`POST /api/ai/chat/` → `AIService.chat()` injecte un `context_snapshot` (données profil autorisées) → OpenAI → réponse personnalisée → historisée dans `AIConversation`/`AIMessage`. Clé API **jamais** exposée.

---

## 7. Sécurité & RGPD (intégrés dès la conception)

JWT + refresh · mots de passe hashés (Argon2/PBKDF2) · permissions par rôle (`IsOwner`, `HasPermission`) · validation double front (Zod) + back (serializers) · CORS/CSRF configurés · rate limiting (throttling DRF + Redis) · limite de taille et validation MIME des uploads · secrets en variables d'environnement · HTTPS/HSTS en prod · logs & journal d'audit (`ActivityLog`).
RGPD : consentement, export des données (`GET /api/account/export/`), suppression du compte (cascade), minimisation, préférences.

---

## 8. Cartographie des endpoints (aperçu)

```
Auth        /api/auth/register  · login · logout · token/refresh · verify-email · password/reset
Profil      /api/profile/ (GET,PUT) · /api/onboarding/ (POST)
Fitness     /api/fitness/calculate/ (estimations)
Exercices   /api/exercises/ · /api/muscle-groups/ · /api/equipment/
Programmes  /api/programs/ · /api/programs/generate/
Séances     /api/workouts/{id}/ · /api/workout-sessions/ (POST,GET) · .../performances/
Nutrition   /api/foods/ · /api/meals/ (GET,POST) · /api/food/analyze/ (POST)
Progression /api/progress/ · /api/measurements/ · /api/progress-photos/
IA          /api/ai/chat/ · /api/ai/conversations/
Reco        /api/recommendations/
Divers      /api/notifications/ · /api/favorites/ · /api/articles/
Admin       /api/admin/... (dashboard, users, exercises, programs, foods, roles, logs)
Docs        /api/docs/ (Swagger) · /api/schema/ (OpenAPI)
```

---

## 9. Ordre de construction prévu (rappel des phases)

1. ✅ **Phase 1 — Architecture** (ce document)
2. Scaffold Docker + PostgreSQL + tous les modèles & migrations
3. Backend core + DRF
4. Authentification (JWT, email, reset, permissions)
5. Onboarding + calculs fitness
6. Dashboard + graphiques
7-9. Exercices → Programmes → Séance active
10. Nutrition
11. Progression
12. Assistant IA (OpenAI)
13. Analyse de repas (Vision)
14. Notifications & recommandations
15. Back Office admin
16-18. Sécurité → Tests → Optimisation
19-20. Documentation + Cahier des charges + Déploiement

Le projet reste **exécutable à chaque phase**.

---

## 10. ✅ Ce que j'attends de toi (validation)

Avant d'écrire le moindre code (Phase 2), dis-moi :

1. **L'architecture globale et le découpage en apps te conviennent-ils ?**
2. **Le schéma de base de données** : entités et relations OK, ou tu veux ajouter/retirer/renommer quelque chose ?
3. **Redis + Celery** : je les inclus (recommandé pour emails/IA/notifs asynchrones) ou tu préfères une version simplifiée sans Celery pour commencer plus léger ?
4. **State management front** : Context+Zustand+TanStack Query te va, ou tu as une préférence (Redux) ?
5. **Connecte le dossier du projet** sur ton PC (bouton « Add folder » dans l'app desktop) pour que je puisse écrire le code directement dedans en Phase 2.

Dès que tu valides, je lance la **Phase 2** : scaffold complet Docker + Django + React + PostgreSQL avec toutes les migrations, et je te donne les commandes pour lancer le projet.
