# FITAI — Cahier des charges

**Projet :** FITAI — *Your intelligent fitness companion*
**Type :** Application web SaaS de coaching sportif, nutritionnel et de suivi de progression, avec assistant IA.
**Contexte :** Projet de fin d'études / soutenance académique.

> ⚠️ FITAI fournit des **estimations** et **n'est pas un dispositif médical**. Les résultats ne remplacent pas l'avis d'un professionnel de santé.

---

## 1. Présentation générale
FITAI est une plateforme web qui accompagne chaque utilisateur dans sa pratique sportive : création d'un profil, définition d'objectifs, génération d'un programme d'entraînement personnalisé, suivi des séances, suivi nutritionnel (dont analyse de repas par photo), suivi de la progression, et échange avec un assistant IA. Un back office permet aux administrateurs de gérer le contenu et les utilisateurs.

## 2. Contexte
Le marché du fitness numérique est en forte croissance, mais les outils existants sont souvent soit trop simples (simples journaux), soit fragmentés (une app pour l'entraînement, une autre pour la nutrition). FITAI propose une expérience unifiée et personnalisée grâce à un moteur de règles et à l'IA.

## 3. Problématique
Comment offrir à un utilisateur non expert un accompagnement sportif et nutritionnel **personnalisé, cohérent et motivant**, tout en restant techniquement défendable, sécurisé et respectueux des données personnelles ?

## 4. Objectifs
- Générer un profil sportif à partir d'un onboarding progressif.
- Estimer les besoins énergétiques et proposer un objectif nutritionnel.
- Générer un programme d'entraînement adapté au profil.
- Suivre séances, repas, poids et mensurations.
- Fournir un assistant IA et des recommandations personnalisées.
- Offrir un back office complet d'administration.

## 5. Périmètre
**Inclus :** front office authentifié, onboarding, dashboard, entraînement, nutrition, progression, IA, recommandations, notifications in-app, back office, API REST, RGPD.
**Exclus (évolutions futures) :** application mobile native, intégrations objets connectés (Google Fit / Apple Health), paiement en ligne réel, coaching vidéo/posture, communauté.

## 6. Public cible
Débutants et pratiquants intermédiaires souhaitant un accompagnement structuré ; administrateurs/coachs gérant le catalogue et les contenus.

## 7. Personas
- **Sara, 25 ans, débutante** — veut perdre du poids, peu de matériel, 3 séances/semaine. Besoin : simplicité et guidage.
- **Yassine, 30 ans, intermédiaire** — veut prendre de la masse, salle équipée. Besoin : programme progressif et suivi des performances.
- **Admin/Coach** — gère exercices, programmes, aliments et contenus éducatifs.

## 8. Besoins fonctionnels
Authentification (inscription, connexion, vérification email, reset), onboarding 12 étapes, calculs fitness (IMC, MB, DEJ, macros), dashboard, gestion des exercices/séances/programmes, séance active, nutrition (aliments, repas, macros, analyse photo), progression (poids, mensurations, photos), assistant IA, recommandations, notifications, favoris, historique, profil, back office (utilisateurs, exercices, programmes, aliments, CMS, rôles/permissions, journal d'activité), statistiques.

## 9. Besoins non fonctionnels
- **Sécurité :** JWT, mots de passe hashés (Argon2), permissions, throttling, validation double, CORS/CSRF, limitation des uploads.
- **Performance :** pagination, cache Redis, requêtes optimisées (select/prefetch_related), lazy loading, code splitting.
- **Maintenabilité :** architecture modulaire (apps Django, modules React), services isolés, tests.
- **Portabilité :** Docker, séparation dev/prod, variables d'environnement.
- **Accessibilité & responsive :** mobile-first, navigation clavier, contrastes, structure sémantique.
- **Conformité :** RGPD (consentement, export, suppression, minimisation).

## 10. Fonctionnalités (détail)
Voir §8. Chaque fonctionnalité est reliée à la base de données et exposée via l'API REST ; aucune donnée n'est simulée côté frontend.

## 11. Parcours utilisateurs
1. **Inscription → onboarding → dashboard :** l'utilisateur crée un compte, complète 12 étapes, obtient un profil, des estimations nutritionnelles et un premier programme.
2. **Séance :** consultation du programme → séance active (chronomètre, séries, repos) → résumé (volume, calories estimées).
3. **Nutrition :** recherche/ajout d'aliments ou analyse d'une photo → confirmation → tableau de bord nutritionnel.
4. **Progression :** saisie du poids/mensurations → graphiques d'évolution.
5. **Coach IA :** questions en langage naturel, réponses contextualisées.

## 12. Interfaces
Pages publiques (Landing, Features, Pricing, FAQ, Contact, Login, Register) ; espace utilisateur (Onboarding, Dashboard, Entraînement, Séance active, Nutrition, Analyse repas, Progression, Coach IA, Notifications, Favoris, Profil, Réglages) ; back office (Dashboard, Utilisateurs, Exercices, Programmes, Aliments, Articles, Rôles, Permissions, Journal d'activité, Réglages).

## 13. Architecture
Frontend React/TypeScript (SPA) → API REST (Django REST Framework) → Services métier → PostgreSQL. Services transverses : Redis (cache/broker), Celery (tâches asynchrones). L'IA est isolée dans un `AIService` (fournisseur OpenAI, remplaçable). Détail complet dans `01_architecture.md`.

## 14. UML (vues principales)
- **Cas d'utilisation :** Utilisateur (s'inscrire, compléter onboarding, consulter dashboard, réaliser une séance, enregistrer un repas, analyser une photo, suivre sa progression, discuter avec l'IA) ; Admin (gérer utilisateurs, exercices, programmes, aliments, contenus, rôles).
- **Diagramme de classes :** cf. modèles Django (§15).
- **Séquence — analyse de repas :** Utilisateur → Frontend → `POST /api/food/analyze/` → `MealPhotoAnalysisService` → `AIService` → OpenAI Vision → estimations → confirmation → `POST /api/meals/`.

## 15. Base de données
Base PostgreSQL normalisée. Entités principales : User, Role, Permission, UserProfile, FitnessGoal, NutritionGoal, MuscleGroup, Equipment, Category, Exercise, TrainingProgram, Workout, WorkoutExercise, WorkoutSession, WorkoutPerformance, Food, Meal, MealItem, ProgressRecord, BodyMeasurement, ProgressPhoto, AIConversation, AIMessage, Recommendation, Notification, Favorite, Article, Plan, Subscription, Testimonial, ContactMessage, ActivityLog. Relations et index détaillés dans `01_architecture.md`.

## 16. API
API REST documentée (OpenAPI/Swagger à `/api/docs/`). Principales routes dans `03_api.md`.

## 17. Sécurité
JWT (access/refresh, rotation), Argon2, permissions par rôle (RBAC), throttling (anon/user), validation serializers, CORS restreint, en-têtes de sécurité en prod (HSTS, nosniff, cookies sécurisés), validation et limite de taille des uploads, secrets via variables d'environnement, journal d'audit.

## 18. RGPD
Consentement (champ `accepted_privacy_at`), export des données, suppression du compte (cascade des données personnelles), minimisation (contexte IA restreint), préférences de notification, politique de confidentialité.

## 19. Tests
Tests unitaires (calculs fitness), tests d'intégration API (auth, onboarding, permissions, isolation des données). Exécution : `pytest` (backend), `vitest` (frontend). Cible : couvrir les calculs, l'authentification et le contrôle d'accès.

## 20. Déploiement
Conteneurisation Docker (db, redis, backend, celery, celery-beat, frontend). Environnements séparés dev/prod. Procédure détaillée dans `04_deploiement.md`.

## 21. Maintenance
Logs applicatifs, journal d'activité, migrations versionnées, dépendances épinglées, structure modulaire facilitant les évolutions. Sauvegardes de la base recommandées en production.

## 22. Planning (phases)
20 phases : architecture → base de données → backend → authentification → onboarding → dashboard → entraînement → programmes → séances → nutrition → progression → IA → analyse repas → notifications → back office → sécurité → tests → optimisation → documentation → déploiement.

## 23. Livrables
Code source (backend + frontend), Docker & configuration, migrations, jeu de données de démonstration, documentation (architecture, API, base de données, déploiement, cahier des charges), tests.

## 24. Critères de validation
- Le projet démarre via `docker compose up`.
- Un utilisateur peut s'inscrire, compléter l'onboarding et obtenir un programme.
- Les données sont persistées et protégées par utilisateur.
- Les routes privées sont protégées ; l'admin est séparé.
- Les tests passent.
- Les estimations sont clairement présentées comme non médicales.

## 25. Évolutions futures
Application mobile, smartwatch, synchronisation Google Fit / Apple Health, fréquence cardiaque, analyse vidéo des mouvements et détection de posture, coaching vocal, communauté et challenges, gamification et badges, abonnement Premium (paiement réel).
