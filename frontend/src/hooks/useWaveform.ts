import { useCallback, useEffect, useMemo, useState } from "react";
import { useWebSocket } from "./useWebSocket";
import { updateABP } from "../services/apiClient";
import type { ABPGenerateRequest, WaveformData, WaveformResponse } from "../types/abp";

const DEFAULT_PARAMETERS: ABPGenerateRequest = {
  systolic: 120,
  diastolic: 80,
  heartRate: 75,
  duration: 5.0,
  sampleRate: 500,
  beatOnly: false,
};

type UseWaveformResult = {
  parameters: ABPGenerateRequest;
  waveform: WaveformData | null;
  isUpdating: boolean;
  error: string | null;
  updateParameters: (payload: ABPGenerateRequest) => void;
};

export function useWaveform(): UseWaveformResult {
  const [parameters, setParameters] = useState<ABPGenerateRequest>(DEFAULT_PARAMETERS);
  const [waveform, setWaveform] = useState<WaveformData | null>(null);
  const [isUpdating, setIsUpdating] = useState(false);
  const [error, setError] = useState<string | null>(null);

  useWebSocket((response: WaveformResponse) => {
    setWaveform({
      time: response.samples.map(s => s.time),
      samples: response.samples.map(s => s.pressure),
      color: "#ef4444",
      label: "ABP",
    });
    // Sync UI parameters with what the backend is broadcasting
    setParameters(prev => ({
      ...prev,
      systolic: response.patient_state.systolic_pressure,
      diastolic: response.patient_state.diastolic_pressure,
      heartRate: response.patient_state.heart_rate,
    }));
  });

  const updateParameters = useCallback(async (payload: ABPGenerateRequest) => {
    if (payload.systolic <= payload.diastolic || payload.heartRate <= 0) {
      setError("Invalid parameters: systolic must be greater than diastolic and HR must be positive.");
      return;
    }
    
    setIsUpdating(true);
    setError(null);
    try {
      await updateABP({
        systolic_pressure: payload.systolic,
        diastolic_pressure: payload.diastolic,
        heart_rate: payload.heartRate,
      });
      // the websocket will push the new waveform automatically
    } catch (e) {
      setError(e instanceof Error ? e.message : "Failed to update ABP parameters");
    } finally {
      setIsUpdating(false);
    }
  }, []);

  return useMemo(
    () => ({
      parameters,
      waveform,
      isUpdating,
      error,
      updateParameters,
    }),
    [parameters, waveform, isUpdating, error, updateParameters]
  );
}
