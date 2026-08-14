import { api } from "./client";
import type { Recommendation } from "@/types";

export const recommendationsApi = {
  list: () => api.get("/recommendations/").then((r) => r.data.results as Recommendation[]),
  refresh: () => api.post("/recommendations/refresh/").then((r) => r.data as Recommendation[]),
};
export const notificationsApi = {
  list: () => api.get("/notifications/").then((r) => r.data.results),
  unreadCount: () => api.get("/notifications/unread_count/").then((r) => r.data.count),
};
