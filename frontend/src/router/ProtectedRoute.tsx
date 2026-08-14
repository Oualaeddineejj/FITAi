import { Navigate, Outlet } from "react-router-dom";
import { useAuthStore } from "@/store/auth.store";

export default function ProtectedRoute() {
  const isAuth = useAuthStore((s) => s.isAuthenticated);
  return isAuth ? <Outlet /> : <Navigate to="/login" replace />;
}
