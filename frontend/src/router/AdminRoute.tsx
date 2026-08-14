import { Navigate, Outlet } from "react-router-dom";
import { useAuthStore } from "@/store/auth.store";

export default function AdminRoute() {
  const user = useAuthStore((s) => s.user);
  return user?.is_staff ? <Outlet /> : <Navigate to="/dashboard" replace />;
}
