export type ABPUpdateRequest = {
  systolic_pressure: number;
  diastolic_pressure: number;
  heart_rate: number;
};

export type ABPSample = {
  time: number;
  pressure: number;
};

export type PatientState = {
  systolic_pressure: number;
  diastolic_pressure: number;
  heart_rate: number;
  respiratory_rate: number;
  mean_arterial_pressure: number;
};

export type WaveformResponse = {
  sampling_hz: number;
  duration_seconds: number;
  samples: ABPSample[];
  patient_state: PatientState;
};

export type WebSocketWaveformMessage = {
  type: "abp_waveform";
  payload: WaveformResponse;
};

export type ABPGenerateRequest = {
  systolic: number;
  diastolic: number;
  heartRate: number;
  duration: number;
  sampleRate: number;
  beatOnly?: boolean;
};

export type ABPGenerateResponse = {
  time: number[];
  samples: number[];
};

export type WaveformData = {
  time: number[];
  samples: number[];
  color: string;
  label: string;
};
