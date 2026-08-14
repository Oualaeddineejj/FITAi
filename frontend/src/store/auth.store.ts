import { create } from "zustand";
import type { User } from "@/types";
import { tokenStore } from "@/api/client";

interface AuthState {
  user: User | null;
  isAuthenticated: boolean;
  setSession: (user: User, tokens: { access: string; refresh: string }) => void;
  logout: () => void;
}

export const useAuthStore = create<AuthState>((set) => ({
  user: null,
  isAuthenticated: false,
  setSession: (user, tokens) => {
    tokenStore.set(tokens);
    set({ user, isAuthenticated: true });
  },
  logout: () => {
    tokenStore.clear();
    set({ user: null, isAuthenticated: false });
  },
}));
