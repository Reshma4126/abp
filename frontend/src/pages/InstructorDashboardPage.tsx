import InstructorPanel from "../components/controls/InstructorPanel";
import MonitorCard from "../components/monitor/MonitorCard";
import ApiStatus from "../components/common/ApiStatus";
import type { ABPGenerateRequest } from "../types/abp";

type InstructorDashboardPageProps = {
  values: ABPGenerateRequest;
  isUpdating: boolean;
  error: string | null;
  onParametersChange: (payload: ABPGenerateRequest) => void;
};

export default function InstructorDashboardPage({
  values,
  isUpdating,
  error,
  onParametersChange,
}: InstructorDashboardPageProps) {
  return (
    <div className="space-y-4">
      <MonitorCard title="Instructor Dashboard" subtitle="ABP Controls">
        <div className="mb-4 flex flex-wrap items-center gap-3 text-sm">
          <span className="inline-flex items-center rounded-full bg-emerald-500/20 px-3 py-1 text-emerald-300">
            Backend Equation Stream
          </span>
          <ApiStatus />
        </div>
        <InstructorPanel
          values={values}
          isUpdating={isUpdating}
          error={error}
          onParametersChange={onParametersChange}
        />
      </MonitorCard>
    </div>
  );
}
