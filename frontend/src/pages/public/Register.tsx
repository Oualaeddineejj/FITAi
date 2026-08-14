import { useState } from "react";
import { useNavigate, Link } from "react-router-dom";
import { authApi } from "@/api/auth.api";
import { AuthShell } from "./Login";

export default function Register() {
  const [form, setForm] = useState({ first_name: "", email: "", password: "" });
  const [error, setError] = useState("");
  const navigate = useNavigate();

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault();
    setError("");
    try {
      await authApi.register(form);
      navigate("/login");
    } catch {
      setError("Inscription impossible. Vérifie tes informations.");
    }
  }

  return (
    <AuthShell title="Créer un compte">
      <form onSubmit={onSubmit} className="space-y-4">
        <input className="w-full rounded-xl border p-3" placeholder="Prénom"
          value={form.first_name} onChange={(e) => setForm({ ...form, first_name: e.target.value })} />
        <input className="w-full rounded-xl border p-3" type="email" placeholder="Email"
          value={form.email} onChange={(e) => setForm({ ...form, email: e.target.value })} required />
        <input className="w-full rounded-xl border p-3" type="password" placeholder="Mot de passe (8+ caractères)"
          value={form.password} onChange={(e) => setForm({ ...form, password: e.target.value })} required />
        {error && <p className="text-sm text-red-600">{error}</p>}
        <button className="btn-primary w-full py-3">Commencer</button>
      </form>
      <p className="mt-4 text-center text-sm">
        Déjà inscrit ? <Link to="/login" className="text-brand-700 font-medium">Se connecter</Link>
      </p>
    </AuthShell>
  );
}
