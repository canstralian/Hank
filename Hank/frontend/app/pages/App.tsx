import { useState } from "react";

export default function App(): JSX.Element {
  const [status] = useState("Hank platform initialization pending");

  return (
    <div className="min-h-screen bg-slate-950 text-slate-100">
      <main className="mx-auto flex max-w-4xl flex-col gap-6 px-6 py-16">
        <header>
          <h1 className="text-3xl font-semibold">Hank Trading Control Center</h1>
          <p className="mt-2 text-slate-300">
            Frontend scaffolding is ready. Follow the spec-kit tasks to implement strategy authoring,
            backtesting, and monitoring experiences.
          </p>
        </header>
        <section className="rounded-lg border border-slate-800 bg-slate-900/70 p-6">
          <h2 className="text-xl font-medium">Status</h2>
          <p className="mt-2 font-mono text-sm text-emerald-400">{status}</p>
        </section>
      </main>
    </div>
  );
}
