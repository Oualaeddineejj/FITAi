# FITAI — Documentation de l'API REST

Base URL : `/api/` · Authentification : JWT (`Authorization: Bearer <access>`).
Documentation interactive : `/api/docs/` (Swagger) · Schéma : `/api/schema/`.

## Authentification
| Méthode | Route | Description | Auth |
|---|---|---|---|
| POST | `/api/auth/register/` | Inscription | Non |
| POST | `/api/auth/login/` | Connexion → `access` + `refresh` + `user` | Non |
| POST | `/api/auth/token/refresh/` | Rafraîchir le token | Non |
| POST | `/api/auth/logout/` | Déconnexion | Oui |
| GET/PUT | `/api/auth/me/` | Profil du compte | Oui |
| POST | `/api/auth/verify-email/` | Vérifier l'email (token) | Non |
| POST | `/api/auth/password/reset/` | Demande de réinitialisation | Non |
| POST | `/api/auth/password/reset/confirm/` | Confirmer la réinitialisation | Non |
| POST | `/api/auth/password/change/` | Changer le mot de passe | Oui |
| DELETE | `/api/auth/account/delete/` | Supprimer le compte (RGPD) | Oui |

## Profil & fitness
| Méthode | Route | Description |
|---|---|---|
| GET/PUT | `/api/profile/` | Profil sportif |
| POST | `/api/onboarding/` | Complète l'onboarding, génère profil + objectifs + estimations |
| POST | `/api/fitness/calculate/` | Estimations (IMC, MB, DEJ, calories, macros) |
| GET | `/api/dashboard/` | Données agrégées du tableau de bord |

## Entraînement
| Méthode | Route | Description |
|---|---|---|
| GET/POST | `/api/programs/` | Programmes (perso + publics) |
| POST | `/api/programs/generate/` | Génère un programme personnalisé |
| GET | `/api/workouts/` | Séances de l'utilisateur |
| GET/POST | `/api/workout-sessions/` | Séances réalisées |
| POST | `/api/workout-sessions/{id}/complete/` | Terminer une séance (volume estimé) |
| GET | `/api/exercises/` · `/api/muscle-groups/` · `/api/equipment/` · `/api/categories/` | Catalogue |

## Nutrition
| Méthode | Route | Description |
|---|---|---|
| GET/POST | `/api/foods/` | Aliments (recherche `?search=`) |
| GET/POST | `/api/meals/` | Repas (`?date=YYYY-MM-DD`) |
| POST | `/api/food/analyze/` | Analyse d'une photo de repas (estimations) |
| GET | `/api/nutrition/summary/` | Tableau de bord nutritionnel du jour |

## Progression
`GET/POST /api/progress/` · `/api/measurements/` · `/api/progress-photos/`

## IA & recommandations
| Méthode | Route | Description |
|---|---|---|
| POST | `/api/ai/chat/` | Assistant conversationnel (contextualisé) |
| GET | `/api/ai/conversations/` | Historique des conversations |
| GET | `/api/recommendations/` · POST `/api/recommendations/refresh/` | Recommandations |

## Divers
`GET /api/notifications/` (+ `/unread_count/`, `/{id}/read/`) · `GET/POST/DELETE /api/favorites/` · `GET /api/articles/`

## Back office (`/api/admin-api/`, staff requis)
`GET /dashboard/` · `users/` · `roles/` · `permissions/` · `activity-logs/` · `plans/` (lecture publique) · `testimonials/` (lecture publique) · `contact-messages/` (création publique).

## Format des erreurs
```json
{ "success": false, "status_code": 400, "errors": { "champ": ["message"] } }
```
