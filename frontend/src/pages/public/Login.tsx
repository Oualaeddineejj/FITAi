import { useState } from "react";
import { useNavigate, Link } from "react-router-dom";
import { authApi } from "@/api/auth.api";
import { useAuthStore } from "@/store/auth.store";

export default function Login() {
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [error, setError] = useState("");
  const setSession = useAuthStore((s) => s.setSession);
  const navigate = useNavigate();

  async function onSubmit(e: React.FormEvent) {
    e.preventDefault();
    setError("");
    try {
      const tokens = await authApi.login({ email, password });
      const me = await (await import("@/api/auth.api")).authApi.me();
      setSession(me, tokens);
      navigate("/dashboard");
    } catch {
      setError("Identifiants invalides.");
    }
  }

  return (
    <AuthShell title="Connexion">
      <form onSubmit={onSubmit} className="space-y-4">
        <input className="w-full rounded-xl border p-3" type="email" placeholder="Email"
          value={email} onChange={(e) => setEmail(e.target.value)} required />
        <input className="w-full rounded-xl border p-3" type="password" placeholder="Mot de passe"
          value={password} onChange={(e) => setPassword(e.target.value)} required />
        {error && <p className="text-sm text-red-600">{error}</p>}
        <button className="btn-primary w-full py-3">Se connecter</button>
      </form>
      <p className="mt-4 text-center text-sm">
        Pas de compte ? <Link to="/register" className="text-brand-700 font-medium">S'inscrire</Link>
      </p>
    </AuthShell>
  );
}

function AuthShell({ title, children }: { title: string; children: React.ReactNode }) {
  return (
    <div className="grid min-h-screen place-items-center bg-gray-50 px-4">
      <div className="card w-full max-w-md">
        <Link to="/" className="mb-6 block text-center text-2xl font-bold text-brand-600">FITAI</Link>
        <h1 className="mb-6 text-center text-xl font-semibold">{title}</h1>
        {children}
      </div>
    </div>
  );
}
export { AuthShell };
