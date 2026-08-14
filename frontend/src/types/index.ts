export interface User {
  id: string;
  email: string;
  first_name?: string;
  is_email_verified: boolean;
  is_staff: boolean;
}

export interface AuthTokens { access: string; refresh: string; }

export interface FitnessEstimates {
  bmi: number; bmi_category: string; bmr: number; tdee: number;
  target_calories: number; protein_g: number; carbs_g: number; fat_g: number;
  disclaimer: string;
}

export interface Paginated<T> {
  count: number; next: string | null; previous: string | null; results: T[];
}
