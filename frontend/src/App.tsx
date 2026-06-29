import { useWaveform } from "./hooks/useWaveform";
import InstructorDashboardPage from "./pages/InstructorDashboardPage";
import AbpMonitorPage from "./pages/AbpMonitorPage";

export default function App() {
  const { waveform, parameters, isUpdating, error, updateParameters } = useWaveform();

  return (
    <main className="min-h-screen bg-slate-950 text-slate-100">
      <section className="mx-auto w-full max-w-7xl px-4 py-6 sm:px-6 lg:px-8">
        <header className="mb-5">
          <p className="text-xs uppercase tracking-[0.35em] text-cyan-300">Healthcare Simulation</p>
          <h1 className="mt-2 text-3xl font-semibold">ABP Monitor Engine</h1>
        </header>

        <div className="grid grid-cols-1 gap-4 xl:grid-cols-2">
          <InstructorDashboardPage
            values={parameters}
            isUpdating={isUpdating}
            error={error}
            onParametersChange={updateParameters}
          />
          <AbpMonitorPage waveform={waveform} parameters={parameters} />
        </div>
      </section>
    </main>
  );
}
