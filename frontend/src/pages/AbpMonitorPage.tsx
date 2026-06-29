import MonitorCanvas from "../components/monitor/MonitorCanvas";
import MonitorCard from "../components/monitor/MonitorCard";
import ParameterDisplay from "../components/monitor/ParameterDisplay";
import type { ABPGenerateRequest, WaveformData } from "../types/abp";

type AbpMonitorPageProps = {
  waveform: WaveformData | null;
  parameters: ABPGenerateRequest;
};

export default function AbpMonitorPage({ waveform, parameters }: AbpMonitorPageProps) {
  return (
    <div className="space-y-4">
      <MonitorCard title="Patient Monitor" subtitle="ABP Module">
        <MonitorCanvas waveform={waveform} className="h-64 w-full rounded-md bg-black" />
      </MonitorCard>

      <MonitorCard title="Hemodynamics">
        <ParameterDisplay parameters={parameters} />
      </MonitorCard>
    </div>
  );
}
