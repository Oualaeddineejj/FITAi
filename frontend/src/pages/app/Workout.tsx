import { useQuery, useQueryClient } from "@tanstack/react-query";
import { workoutsApi } from "@/api/workouts.api";

export default function Workout() {
  const qc = useQueryClient();
  const { data: programs } = useQuery({ queryKey: ["programs"], queryFn: workoutsApi.programs });

  async function generate() {
    await workoutsApi.generate();
    qc.invalidateQueries({ queryKey: ["programs"] });
  }

  return (
    <div className="p-6 md:p-8">
      <div className="mb-6 flex items-center justify-between">
        <h1 className="text-2xl font-bold">Mon entraînement</h1>
        <button className="btn-primary" onClick={generate}>Générer un programme</button>
      </div>
      {programs?.length ? programs.map((p: any) => (
        <div key={p.id} className="card mb-4">
          <h3 className="font-semibold text-brand-700">{p.name}</h3>
          <p className="text-sm text-gray-500">{p.level} · {p.sessions_per_week} séances/sem · {p.duration_weeks} sem.</p>
          <div className="mt-3 space-y-2">
            {p.workouts?.map((w: any) => (
              <div key={w.id} className="rounded-xl bg-gray-50 p-3">
                <p className="font-medium">{w.name} <span className="text-sm text-gray-400">({w.items?.length || 0} exercices)</span></p>
              </div>
            ))}
          </div>
        </div>
      )) : <div className="card text-gray-400">Aucun programme. Clique sur « Générer un programme ».</div>}
    </div>
  );
}
