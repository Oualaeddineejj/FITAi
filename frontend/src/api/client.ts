import axios from "axios";

const BASE_URL = import.meta.env.VITE_API_URL || "http://localhost:8000/api";

export const api = axios.create({ baseURL: BASE_URL });

// Injecte le token JWT
api.interceptors.request.use((config) => {
  const token = tokenStore.access;
  if (token) config.headers.Authorization = `Bearer ${token}`;
  return config;
});

// Rafraîchit automatiquement le token à l'expiration
api.interceptors.response.use(
  (res) => res,
  async (error) => {
    const original = error.config;
    if (error.response?.status === 401 && !original._retry && tokenStore.refresh) {
      original._retry = true;
      try {
        const { data } = await axios.post(`${BASE_URL}/auth/token/refresh/`, {
          refresh: tokenStore.refresh,
        });
        tokenStore.access = data.access;
        original.headers.Authorization = `Bearer ${data.access}`;
        return api(original);
      } catch {
        tokenStore.clear();
      }
    }
    return Promise.reject(error);
  }
);

// Stockage en mémoire (pas de localStorage côté artifact ; en prod : httpOnly cookie recommandé)
export const tokenStore = {
  access: "" as string,
  refresh: "" as string,
  set(t: { access: string; refresh: string }) { this.access = t.access; this.refresh = t.refresh; },
  clear() { this.access = ""; this.refresh = ""; },
};
