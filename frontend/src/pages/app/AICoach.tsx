import { useState } from "react";
import { aiApi } from "@/api/ai.api";

interface Msg { role: "user" | "assistant"; content: string; }

export default function AICoach() {
  const [messages, setMessages] = useState<Msg[]>([
    { role: "assistant", content: "Salut ! Je suis ton coach FITAI. Pose-moi une question sur ton entraînement ou ta nutrition. (Mes réponses sont des estimations, pas un avis médical.)" },
  ]);
  const [input, setInput] = useState("");
  const [conv, setConv] = useState<string | undefined>();
  const [loading, setLoading] = useState(false);

  async function send() {
    if (!input.trim()) return;
    const q = input;
    setMessages((m) => [...m, { role: "user", content: q }]);
    setInput(""); setLoading(true);
    try {
      const res = await aiApi.chat(q, conv);
      setConv(res.conversation);
      setMessages((m) => [...m, { role: "assistant", content: res.answer }]);
    } catch {
      setMessages((m) => [...m, { role: "assistant", content: "Désolé, une erreur est survenue." }]);
    } finally { setLoading(false); }
  }

  const suggestions = ["Quelle séance aujourd'hui ?", "Je n'ai que 30 minutes.", "Combien de protéines viser ?"];

  return (
    <div className="flex h-screen flex-col p-6 md:p-8">
      <h1 className="mb-4 text-2xl font-bold">Coach IA 🤖</h1>
      <div className="card flex-1 space-y-3 overflow-auto">
        {messages.map((m, i) => (
          <div key={i} className={`max-w-[80%] rounded-2xl px-4 py-2 ${m.role === "user" ? "ml-auto bg-brand-600 text-white" : "bg-gray-100 text-ink-800"}`}>
            {m.content}
          </div>
        ))}
        {loading && <div className="text-sm text-gray-400">FITAI réfléchit…</div>}
      </div>
      <div className="mt-3 flex flex-wrap gap-2">
        {suggestions.map((s) => (
          <button key={s} className="rounded-full bg-brand-50 px-3 py-1 text-sm text-brand-700" onClick={() => setInput(s)}>{s}</button>
        ))}
      </div>
      <div className="mt-3 flex gap-2">
        <input className="flex-1 rounded-xl border p-3" value={input} placeholder="Écris ton message…"
          onChange={(e) => setInput(e.target.value)} onKeyDown={(e) => e.key === "Enter" && send()} />
        <button className="btn-primary px-6" onClick={send} disabled={loading}>Envoyer</button>
      </div>
    </div>
  );
}
