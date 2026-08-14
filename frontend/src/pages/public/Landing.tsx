import { Link } from "react-router-dom";

export default function Landing() {
  return (
    <div className="min-h-screen bg-white text-ink-900">
      <header className="mx-auto flex max-w-6xl items-center justify-between px-6 py-5">
        <div className="flex items-center gap-2">
          <span className="grid h-9 w-9 place-items-center rounded-xl bg-brand-600 text-white font-bold">F</span>
          <span className="text-xl font-bold">FITAI</span>
        </div>
        <nav className="flex items-center gap-3">
          <Link to="/login" className="btn-ghost">Connexion</Link>
          <Link to="/register" className="btn-primary">Start Your Journey</Link>
        </nav>
      </header>

      <section className="mx-auto max-w-6xl px-6 pt-16 pb-24 text-center">
        <p className="mb-3 inline-block rounded-full bg-brand-50 px-4 py-1 text-sm font-medium text-brand-700">
          Your intelligent fitness companion
        </p>
        <h1 className="mx-auto max-w-3xl text-5xl font-extrabold tracking-tight">
          Ton coach sportif et nutritionnel, <span className="text-brand-600">propulsé par l'IA</span>
        </h1>
        <p className="mx-auto mt-5 max-w-2xl text-lg text-ink-700">
          Programmes personnalisés, suivi de progression, analyse de repas par photo et un
          assistant IA disponible 24/7. FITAI s'adapte à ton profil et à tes objectifs.
        </p>
        <div className="mt-8 flex justify-center gap-3">
          <Link to="/register" className="btn-primary px-6 py-3 text-lg">Start Your Journey</Link>
          <a href="#features" className="btn-ghost px-6 py-3 text-lg">Découvrir</a>
        </div>
        <p className="mt-6 text-xs text-gray-400">
          FITAI fournit des estimations et n'est pas un dispositif médical.
        </p>
      </section>

      <section id="features" className="border-t bg-gray-50 py-20">
        <div className="mx-auto grid max-w-6xl gap-6 px-6 md:grid-cols-3">
          {[
            ["Personnalisation", "Un profil sportif généré après un onboarding en 12 étapes."],
            ["Coaching IA", "Un assistant qui répond à tes questions avec le contexte de ton profil."],
            ["Nutrition & Progression", "Suivi des calories, macros, poids et mensurations."],
          ].map(([title, desc]) => (
            <div key={title} className="card">
              <h3 className="mb-2 text-lg font-semibold text-brand-700">{title}</h3>
              <p className="text-ink-700">{desc}</p>
            </div>
          ))}
        </div>
      </section>

      <footer className="border-t py-8 text-center text-sm text-gray-500">
        © {new Date().getFullYear()} FITAI — Démonstration académique.
      </footer>
    </div>
  );
}
