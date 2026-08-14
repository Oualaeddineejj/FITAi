import { api } from "./client";

export const workoutsApi = {
  programs: () => api.get("/programs/").then((r) => r.data.results),
  generate: () => api.post("/programs/generate/").then((r) => r.data),
  sessions: () => api.get("/workout-sessions/").then((r) => r.data.results),
  createSession: (data: any) => api.post("/workout-sessions/", data).then((r) => r.data),
  completeSession: (id: string) => api.post(`/workout-sessions/${id}/complete/`).then((r) => r.data),
};
