import { useState } from "react";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { nutritionApi } from "@/api/nutrition.api";

const today = new Date().toISOString().slice(0, 10);

export default function Nutrition() {
  const qc = useQueryClient();
  const [date] = useState(today);
  const [analysis, setAnalysis] = useState<any[]>([]);
  const { data: summary } = useQuery({ queryKey: ["nutriSummary", date], queryFn: () => nutritionApi.summary(date) });
  const { data: meals } = useQuery({ queryKey: ["meals", date], queryFn: () => nutritionApi.meals(date) });

  async function onPhoto(e: React.ChangeEvent<HTMLInputElement>) {
    const file = e.target.files?.[0];
    if (!file) return;
    const res = await nutritionApi.analyzePhoto(file);
    setAnalysis(res.items || []);
  }

  async function saveAnalysis() {
    await nutritionApi.addMeal({
      date, meal_type: "lunch", source: "photo",
      items_input: analysis.map((i) => ({ food_name: i.name, quantity_g: i.quantity_g, calories: i.calories, protein_g: i.protein_g, carbs_g: i.carbs_g, fat_g: i.fat_g })),
    });
    setAnalysis([]);
    qc.invalidateQueries({ queryKey: ["meals", date] });
    qc.invalidateQueries({ queryKey: ["nutriSummary", date] });
  }

  return (
    <div className="p-6 md:p-8">
      <h1 className="mb-6 text-2xl font-bold">Nutrition</h1>
      <div className="grid gap-4 md:grid-cols-4">
        <div className="card"><p className="text-sm text-gray-500">Calories</p><p className="text-2xl font-bold">{Math.round(summary?.calories || 0)}</p></div>
        <div className="card"><p className="text-sm text-gray-500">Protéines</p><p className="text-2xl font-bold">{Math.round(summary?.protein_g || 0)} g</p></div>
        <div className="card"><p className="text-sm text-gray-500">Glucides</p><p className="text-2xl font-bold">{Math.round(summary?.carbs_g || 0)} g</p></div>
        <div className="card"><p className="text-sm text-gray-500">Lipides</p><p className="text-2xl font-bold">{Math.round(summary?.fat_g || 0)} g</p></div>
      </div>

      <div className="mt-6 card">
        <h3 className="mb-3 font-semibold">Analyser mon repas (photo)</h3>
        <input type="file" accept="image/*" onChange={onPhoto} />
        {analysis.length > 0 && (
          <div className="mt-4">
            <p className="mb-2 text-sm text-gray-500">Estimations — corrige si besoin, puis enregistre :</p>
            <ul className="space-y-1">
              {analysis.map((i, idx) => (
                <li key={idx} className="flex justify-between rounded-lg bg-gray-50 p-2 text-sm">
                  <span>{i.name} — {i.quantity_g} g</span><span>{i.calories} kcal</span>
                </li>
              ))}
            </ul>
            <button className="btn-primary mt-3" onClick={saveAnalysis}>Enregistrer le repas</button>
          </div>
        )}
      </div>

      <div className="mt-6 card">
        <h3 className="mb-3 font-semibold">Repas du jour</h3>
        {meals?.length ? meals.map((m) => (
          <div key={m.id} className="flex justify-between border-b py-2 text-sm last:border-0">
            <span className="capitalize">{m.meal_type}</span>
            <span>{Math.round(m.total_calories)} kcal</span>
          </div>
        )) : <p className="text-sm text-gray-400">Aucun repas enregistré.</p>}
      </div>
      <p className="mt-6 text-xs text-gray-400">Analyses et valeurs nutritionnelles = estimations.</p>
    </div>
  );
}
