import { Link, useLocation, Outlet } from "react-router-dom";
import { useAuthStore } from "@/store/auth.store";

const NAV = [
  ["/dashboard", "Tableau de bord"],
  ["/workout", "Entraînement"],
  ["/nutrition", "Nutrition"],
  ["/progress", "Progression"],
  ["/coach", "Coach IA"],
  ["/profile", "Profil"],
];

export default function AppLayout() {
  const loc = useLocation();
  const logout = useAuthStore((s) => s.logout);
  const user = useAuthStore((s) => s.user);
  return (
    <div className="flex min-h-screen bg-gray-50">
      <aside className="hidden w-60 flex-col border-r bg-white p-4 md:flex">
        <Link to="/dashboard" className="mb-8 flex items-center gap-2 px-2">
          <span className="grid h-8 w-8 place-items-center rounded-lg bg-brand-600 font-bold text-white">F</span>
          <span className="text-lg font-bold">FITAI</span>
        </Link>
        <nav className="flex-1 space-y-1">
          {NAV.map(([to, label]) => (
            <Link key={to} to={to}
              className={`block rounded-xl px-3 py-2 text-sm font-medium ${
                loc.pathname === to ? "bg-brand-50 text-brand-700" : "text-ink-700 hover:bg-gray-100"
              }`}>{label}</Link>
          ))}
          {user?.is_staff && (
            <Link to="/admin" className="block rounded-xl px-3 py-2 text-sm font-medium text-ink-700 hover:bg-gray-100">
              Back Office
            </Link>
          )}
        </nav>
        <button className="btn-ghost mt-4 justify-start" onClick={logout}>Déconnexion</button>
      </aside>
      <main className="flex-1 overflow-auto">
        <Outlet />
      </main>
    </div>
  );
}
