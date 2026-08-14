import { useState } from "react";
import { useNavigate } from "react-router-dom";
import { profileApi } from "@/api/profile.api";

const GOALS = [
  ["lose_weight", "Perdre du poids"], ["maintain_weight", "Maintenir"],
  ["gain_weight", "Prendre du poids"], ["gain_muscle", "Masse musculaire"],
  ["gain_strength", "Force"], ["improve_endurance", "Endurance"],
  ["improve_fitness", "Condition physique"],
];
const LEVELS = [["beginner", "Débutant"], ["intermediate", "Intermédiaire"], ["advanced", "Avancé"]];

export default function Onboarding() {
  const [step, setStep] = useState(0);
  const [form, setForm] = useState<any>({
    first_name: "", age: 25, gender: "male", height_cm: 175, weight_kg: 70,
    fitness_level: "beginner", goal_type: "improve_fitness", sessions_per_week: 3,
    session_duration_min: 45, activity_level: "moderate", sport_preferences: [], constraints: [],
  });
  const navigate = useNavigate();
  const set = (k: string, v: any) => setForm({ ...form, [k]: v });
  const steps = [
    { label: "Ton prénom", field: <Input value={form.first_name} onChange={(v: any) => set("first_name", v)} placeholder="Prénom" /> },
    { label: "Ton âge", field: <Input type="number" value={form.age} onChange={(v: any) => set("age", +v)} /> },
    { label: "Sexe", field: <Choice options={[["male", "Homme"], ["female", "Femme"], ["other", "Autre"]]} value={form.gender} onChange={(v: any) => set("gender", v)} /> },
    { label: "Taille (cm)", field: <Input type="number" value={form.height_cm} onChange={(v: any) => set("height_cm", +v)} /> },
    { label: "Poids (kg)", field: <Input type="number" value={form.weight_kg} onChange={(v: any) => set("weight_kg", +v)} /> },
    { label: "Niveau sportif", field: <Choice options={LEVELS} value={form.fitness_level} onChange={(v: any) => set("fitness_level", v)} /> },
    { label: "Ton objectif", field: <Choice options={GOALS} value={form.goal_type} onChange={(v: any) => set("goal_type", v)} /> },
    { label: "Séances par semaine", field: <Input type="number" value={form.sessions_per_week} onChange={(v: any) => set("sessions_per_week", +v)} /> },
    { label: "Durée par séance (min)", field: <Input type="number" value={form.session_duration_min} onChange={(v: any) => set("session_duration_min", +v)} /> },
  ];
  const last = step === steps.length - 1;

  async function finish() {
    try {
      await profileApi.onboarding(form);
      navigate("/dashboard");
    } catch { alert("Erreur lors de la création du profil."); }
  }

  return (
    <div className="grid min-h-screen place-items-center bg-gray-50 px-4">
      <div className="card w-full max-w-lg">
        <div className="mb-6 h-2 w-full rounded-full bg-gray-100">
          <div className="h-2 rounded-full bg-brand-500 transition-all"
            style={{ width: `${((step + 1) / steps.length) * 100}%` }} />
        </div>
        <p className="mb-1 text-sm text-gray-400">Étape {step + 1} / {steps.length}</p>
        <h2 className="mb-6 text-2xl font-bold">{steps[step].label}</h2>
        {steps[step].field}
        <div className="mt-8 flex justify-between">
          <button className="btn-ghost" disabled={step === 0} onClick={() => setStep(step - 1)}>Retour</button>
          {last
            ? <button className="btn-primary" onClick={finish}>Générer mon profil</button>
            : <button className="btn-primary" onClick={() => setStep(step + 1)}>Continuer</button>}
        </div>
      </div>
    </div>
  );
}

function Input({ value, onChange, type = "text", placeholder }: any) {
  return <input className="w-full rounded-xl border p-3 text-lg" type={type} value={value}
    placeholder={placeholder} onChange={(e) => onChange(e.target.value)} />;
}
function Choice({ options, value, onChange }: any) {
  return (
    <div className="grid grid-cols-2 gap-3">
      {options.map(([val, label]: [string, string]) => (
        <button key={val} onClick={() => onChange(val)}
          className={`rounded-xl border p-3 text-left ${value === val ? "border-brand-500 bg-brand-50 text-brand-700" : "hover:bg-gray-50"}`}>
          {label}
        </button>
      ))}
    </div>
  );
}
