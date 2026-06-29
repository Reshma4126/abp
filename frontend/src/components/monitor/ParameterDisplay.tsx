import type { ABPGenerateRequest } from "../../types/abp";

type ParameterDisplayProps = {
  parameters: ABPGenerateRequest;
};

function Value({ label, value, unit }: { label: string; value: number | null; unit: string }) {
  return (
    <div className="rounded-md border border-slate-700 bg-slate-950/70 p-3">
      <p className="text-xs uppercase tracking-wider text-slate-400">{label}</p>
      <p className="mt-1 text-xl font-semibold text-cyan-300">
        {value === null ? "--" : value.toFixed(1)}
        <span className="ml-1 text-sm font-normal text-slate-400">{unit}</span>
      </p>
    </div>
  );
}

export default function ParameterDisplay({ parameters }: ParameterDisplayProps) {
  const map = parameters.diastolic + (parameters.systolic - parameters.diastolic) / 3;

  return (
    <div className="grid grid-cols-2 gap-3 md:grid-cols-4">
      <Value label="SYS" value={parameters.systolic} unit="mmHg" />
      <Value label="DIA" value={parameters.diastolic} unit="mmHg" />
      <Value label="HR" value={parameters.heartRate} unit="bpm" />
      <Value label="MAP" value={map} unit="mmHg" />
    </div>
  );
}
