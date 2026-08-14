import { useState } from "react";
import { useQuery, useQueryClient } from "@tanstack/react-query";
import { LineChart, Line, XAxis, YAxis, Tooltip, ResponsiveContainer } from "recharts";
import { progressApi } from "@/api/progress.api";

export default function Progress() {
  const qc = useQueryClient();
  const [weight, setWeight] = useState("");
  const { data: records } = useQuery({ queryKey: ["progress"], queryFn: progressApi.records });

  async function add() {
    if (!weight) return;
    await progressApi.addRecord({ date: new Date().toISOString().slice(0, 10), weight_kg: +weight });
    setWeight(""); qc.invalidateQueries({ queryKey: ["progress"] });
  }
  const chart = (records || []).slice().reverse().map((r: any) => ({ date: r.date.slice(5), poids: r.weight_kg }));

  return (
    <div className="p-6 md:p-8">
      <h1 className="mb-6 text-2xl font-bold">Progression</h1>
      <div className="card mb-6 flex gap-2">
        <input className="flex-1 rounded-xl border p-3" type="number" placeholder="Poids du jour (kg)"
          value={weight} onChange={(e) => setWeight(e.target.value)} />
        <button className="btn-primary px-6" onClick={add}>Ajouter</button>
      </div>
      <div className="card">
        <h3 className="mb-4 font-semibold">Courbe de poids</h3>
        <ResponsiveContainer width="100%" height={260}>
          <LineChart data={chart}>
            <XAxis dataKey="date" fontSize={12} /><YAxis domain={["auto", "auto"]} fontSize={12} /><Tooltip />
            <Line type="monotone" dataKey="poids" stroke="#12b76a" strokeWidth={2} />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  );
}
