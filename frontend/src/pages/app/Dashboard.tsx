import { useQuery } from "@tanstack/react-query";
import { Link } from "react-router-dom";
import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer, BarChart, Bar } from "recharts";
import { profileApi } from "@/api/profile.api";
import { recommendationsApi } from "@/api/misc.api";
import { useAuthStore } from "@/store/auth.store";
import Stat from "@/components/ui/Stat";

export default function Dashboard() {
  const user = useAuthStore((s) => s.user);
  const { data, isLoading } = useQuery({ queryKey: ["dashboard"], queryFn: profileApi.dashboard });
  const { data: recos } = useQuery({ queryKey: ["recos"], queryFn: recommendationsApi.list });

  if (isLoading) return <div className="p-8 text-gray-400">Chargement…</div>;
  if (!data) return null;

  if (!data.onboarding_completed) {
    return (
      <div className="grid min-h-screen place-items-center p-8">
        <div className="card max-w-md text-center">
          <h2 className="mb-2 text-xl font-bold">Bienvenue sur FITAI 👋</h2>
          <p className="mb-4 text-ink-700">Complète ton profil pour recevoir un programme personnalisé.</p>
          <Link to="/onboarding" className="btn-primary">Démarrer l'onboarding</Link>
        </div>
      </div>
    );
  }

  const weightData = data.weight_series.map((w) => ({ date: w.date.slice(5), poids: w.weight_kg }));
  const macros = [
    { name: "Prot.", val: data.macros_consumed.protein_g, cible: data.macros_target?.protein_g ?? 0 },
    { name: "Gluc.", val: data.macros_consumed.carbs_g, cible: data.macros_target?.carbs_g ?? 0 },
    { name: "Lip.", val: data.macros_consumed.fat_g, cible: data.macros_target?.fat_g ?? 0 },
  ];

  return (
    <div className="p-6 md:p-8">
      <h1 className="mb-6 text-2xl font-bold">Bonjour {data.first_name || user?.first_name || "athlète"} 👋</h1>

      <div className="grid gap-4 md:grid-cols-4">
        <Stat label="Objectif" value={data.goal || "—"} />
        <Stat label="Poids actuel" value={data.current_weight ? `${data.current_weight} kg` : "—"} />
        <Stat label="Calories" value={`${Math.round(data.consumed_calories)} / ${data.target_calories ?? "—"}`} sub="consommées / cibles" />
        <Stat label="Streak 🔥" value={`${data.streak} j`} sub={`${data.sessions_this_week} séances cette semaine`} />
      </div>

      <div className="mt-6 grid gap-6 lg:grid-cols-2">
        <div className="card">
          <h3 className="mb-4 font-semibold">Évolution du poids</h3>
          <ResponsiveContainer width="100%" height={220}>
            <LineChart data={weightData}>
              <XAxis dataKey="date" fontSize={12} /><YAxis domain={["auto", "auto"]} fontSize={12} />
              <Tooltip />
              <Line type="monotone" dataKey="poids" stroke="#12b76a" strokeWidth={2} dot={false} />
            </LineChart>
          </ResponsiveContainer>
        </div>
        <div className="card">
          <h3 className="mb-4 font-semibold">Macros du jour (g)</h3>
          <ResponsiveContainer width="100%" height={220}>
            <BarChart data={macros}>
              <XAxis dataKey="name" fontSize={12} /><YAxis fontSize={12} /><Tooltip />
              <Bar dataKey="cible" fill="#d1fadf" radius={[6, 6, 0, 0]} />
              <Bar dataKey="val" fill="#12b76a" radius={[6, 6, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>
      </div>

      <div className="mt-6 card">
        <h3 className="mb-3 font-semibold">Recommandations FITAI</h3>
        {recos?.length ? (
          <ul className="space-y-2">
            {recos.map((r) => (
              <li key={r.id} className="rounded-xl bg-gray-50 p-3">
                <p className="font-medium text-brand-700">{r.title}</p>
                <p className="text-sm text-ink-700">{r.body}</p>
              </li>
            ))}
          </ul>
        ) : <p className="text-sm text-gray-400">Aucune recommandation pour le moment.</p>}
      </div>
      <p className="mt-6 text-xs text-gray-400">Les valeurs affichées sont des estimations et ne remplacent pas un avis médical.</p>
    </div>
  );
}
