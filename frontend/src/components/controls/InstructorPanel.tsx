import type { ABPGenerateRequest } from "../../types/abp";
import SliderInput from "./SliderInput";

type InstructorPanelProps = {
  values: ABPGenerateRequest;
  isUpdating: boolean;
  error: string | null;
  onParametersChange: (payload: ABPGenerateRequest) => void;
};

export default function InstructorPanel({ values, isUpdating, error, onParametersChange }: InstructorPanelProps) {
  const updateField = <K extends keyof ABPGenerateRequest>(key: K, value: ABPGenerateRequest[K]) => {
    onParametersChange({ ...values, [key]: value });
  };

  const isInvalid = values.systolic <= values.diastolic || values.heartRate <= 0;

  return (
    <div className="space-y-4">
      <div className="grid grid-cols-1 gap-3 sm:grid-cols-2">
        <SliderInput
          label="SYS"
          value={values.systolic}
          min={40}
          max={250}
          onChange={(v) => updateField("systolic", v)}
        />
        <SliderInput
          label="DIA"
          value={values.diastolic}
          min={20}
          max={180}
          onChange={(v) => updateField("diastolic", v)}
        />
        <SliderInput
          label="HR"
          value={values.heartRate}
          min={20}
          max={220}
          onChange={(v) => updateField("heartRate", v)}
        />
      </div>

          <div className="flex min-h-6 items-center gap-3">
        {isUpdating ? <p className="text-xs text-cyan-300">Updating waveform...</p> : null}
        {isInvalid ? <p className="text-sm text-rose-300">SYS must be greater than DIA.</p> : null}
        {!isInvalid && error ? <p className="text-sm text-rose-300">{error}</p> : null}
      </div>
    </div>
  );
}
