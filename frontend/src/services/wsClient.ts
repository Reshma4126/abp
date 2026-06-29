import type { WebSocketWaveformMessage } from "../types/abp";

const WS_URL = import.meta.env.VITE_WS_URL ?? "ws://localhost:8000/ws/abp";

export class ABPWebSocketClient {
	private socket: WebSocket | null = null;
	private pingTimer: number | null = null;

	connect(onWaveform: (message: WebSocketWaveformMessage) => void): void {
		this.socket = new WebSocket(WS_URL);

		this.socket.onopen = () => {
			this.pingTimer = window.setInterval(() => {
				if (this.socket?.readyState === WebSocket.OPEN) {
					this.socket.send("ping");
				}
			}, 15000);
		};

		this.socket.onmessage = (event) => {
			if (typeof event.data !== "string") {
				return;
			}

			if (event.data === "pong") {
				return;
			}

			try {
				const parsed = JSON.parse(event.data) as WebSocketWaveformMessage;
				if (parsed.type === "abp_waveform") {
					onWaveform(parsed);
				}
			} catch {
				// Ignore malformed payloads so monitor rendering can continue.
			}
		};
	}

	disconnect(): void {
		if (this.pingTimer !== null) {
			window.clearInterval(this.pingTimer);
			this.pingTimer = null;
		}
		this.socket?.close();
		this.socket = null;
	}
}
