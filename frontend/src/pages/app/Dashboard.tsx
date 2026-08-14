import { useAuthStore } from "@/store/auth.store";

export default function Dashboard() {
  const user = useAuthStore((s) => s.user);
  const logout = useAuthStore((s) => s.logout);
  return (
    <div className="min-h-screen bg-gray-50 p-8">
      <div className="mx-auto max-w-5xl">
        <div className="mb-6 flex items-center justify-between">
          <h1 className="text-2xl font-bold">Bonjour {user?.first_name || "athlète"} 👋</h1>
          <button className="btn-ghost" onClick={logout}>Déconnexion</button>
        </div>
        <div className="grid gap-4 md:grid-cols-3">
          <div className="card"><p className="text-sm text-gray-500">Objectif</p><p className="text-xl font-semibold">À définir</p></div>
          <div className="card"><p className="text-sm text-gray-500">Calories du jour</p><p className="text-xl font-semibold">—</p></div>
          <div className="card"><p className="text-sm text-gray-500">Séance du jour</p><p className="text-xl font-semibold">—</p></div>
        </div>
        <p className="mt-8 text-sm text-gray-400">
          Dashboard complet (graphiques, macros, streak…) livré en Phase 6.
        </p>
      </div>
    </div>
  );
}
