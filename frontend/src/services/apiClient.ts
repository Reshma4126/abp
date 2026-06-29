import type {
	ABPGenerateRequest,
	ABPGenerateResponse,
	ABPUpdateRequest,
	PatientState,
	WaveformResponse,
} from "../types/abp";

const API_BASE_URL = import.meta.env.VITE_API_BASE_URL ?? "http://localhost:8000";

async function requestJson<T>(path: string, init?: RequestInit): Promise<T> {
	const response = await fetch(`${API_BASE_URL}${path}`, {
		headers: {
			"Content-Type": "application/json",
			...(init?.headers ?? {}),
		},
		...init,
	});

	if (!response.ok) {
		const text = await response.text();
		throw new Error(`Request failed (${response.status}): ${text}`);
	}

	return (await response.json()) as T;
}

export function fetchWaveform(): Promise<WaveformResponse> {
	return requestJson<WaveformResponse>("/api/abp/waveform");
}

export function fetchPatientState(): Promise<PatientState> {
	return requestJson<PatientState>("/api/abp/state");
}

export function updateABP(payload: ABPUpdateRequest): Promise<WaveformResponse> {
	return requestJson<WaveformResponse>("/api/abp/update", {
		method: "POST",
		body: JSON.stringify(payload),
	});
}

export function generateABP(payload: ABPGenerateRequest): Promise<ABPGenerateResponse> {
	return requestJson<ABPGenerateResponse>("/api/abp/generate", {
		method: "POST",
		body: JSON.stringify(payload),
	});
}
