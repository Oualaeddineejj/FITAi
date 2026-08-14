import { api } from "./client";
import type { DashboardData, FitnessEstimates } from "@/types";

export const profileApi = {
  get: () => api.get("/profile/").then((r) => r.data),
  update: (data: any) => api.put("/profile/", data).then((r) => r.data),
  onboarding: (data: any) =>
    api.post<{ estimates: FitnessEstimates }>("/onboarding/", data).then((r) => r.data),
  dashboard: () => api.get<DashboardData>("/dashboard/").then((r) => r.data),
  calculate: (data: any) => api.post<FitnessEstimates>("/fitness/calculate/", data).then((r) => r.data),
};
