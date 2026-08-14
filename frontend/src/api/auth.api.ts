import { api } from "./client";
import type { AuthTokens, User } from "@/types";

export const authApi = {
  register: (payload: { email: string; password: string; first_name?: string }) =>
    api.post<User>("/auth/register/", payload).then((r) => r.data),
  login: (payload: { email: string; password: string }) =>
    api.post<AuthTokens>("/auth/login/", payload).then((r) => r.data),
  me: () => api.get<User>("/auth/me/").then((r) => r.data),
};
