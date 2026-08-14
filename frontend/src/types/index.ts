export interface User {
  id: string; email: string; first_name?: string;
  is_email_verified: boolean; is_staff: boolean;
}
export interface AuthTokens { access: string; refresh: string; user?: User; }

export interface FitnessEstimates {
  bmi: number; bmi_category: string; bmr: number; tdee: number;
  target_calories: number; protein_g: number; carbs_g: number; fat_g: number;
  disclaimer: string;
}

export interface DashboardData {
  first_name: string;
  goal: string | null;
  current_weight: number | null;
  weight_series: { date: string; weight_kg: number }[];
  target_calories: number | null;
  consumed_calories: number;
  macros_target: { protein_g: number; carbs_g: number; fat_g: number } | null;
  macros_consumed: { protein_g: number; carbs_g: number; fat_g: number };
  sessions_this_week: number;
  total_sessions: number;
  streak: number;
  onboarding_completed: boolean;
}

export interface Paginated<T> { count: number; next: string | null; previous: string | null; results: T[]; }
export interface Meal { id: string; date: string; meal_type: string; total_calories: number; total_protein_g: number; total_carbs_g: number; total_fat_g: number; items: any[]; }
export interface Recommendation { id: string; type: string; title: string; body: string; status: string; }
