import { api } from "./client";
import type { Meal } from "@/types";

export const nutritionApi = {
  meals: (date: string) => api.get(`/meals/?date=${date}`).then((r) => r.data.results as Meal[]),
  addMeal: (data: any) => api.post("/meals/", data).then((r) => r.data),
  summary: (date: string) => api.get(`/nutrition/summary/?date=${date}`).then((r) => r.data),
  searchFood: (q: string) => api.get(`/foods/?search=${encodeURIComponent(q)}`).then((r) => r.data.results),
  analyzePhoto: (file: File) => {
    const fd = new FormData();
    fd.append("image", file);
    return api.post("/food/analyze/", fd).then((r) => r.data);
  },
};
