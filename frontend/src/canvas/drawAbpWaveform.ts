type WavePoint = {
	time: number;
	pressure: number;
};

export type WaveformFrameProvider = () => WavePoint[];

type RendererOptions = {
	lineColor?: string;
	gridColor?: string;
	sweepDurationMs?: number;
	yMin?: number;
	yMax?: number;
};

function resizeCanvas(canvas: HTMLCanvasElement): void {
	const dpr = window.devicePixelRatio || 1;
	const width = Math.max(1, Math.floor(canvas.clientWidth));
	const height = Math.max(1, Math.floor(canvas.clientHeight));
	canvas.width = Math.floor(width * dpr);
	canvas.height = Math.floor(height * dpr);
}

function drawGrid(ctx: CanvasRenderingContext2D, width: number, height: number, color: string): void {
	ctx.save();
	ctx.strokeStyle = color;
	ctx.lineWidth = 1;

	const verticalDivisions = 10;
	const horizontalDivisions = 8;

	for (let i = 0; i <= verticalDivisions; i += 1) {
		const x = (i / verticalDivisions) * width;
		ctx.beginPath();
		ctx.moveTo(x, 0);
		ctx.lineTo(x, height);
		ctx.stroke();
	}

	for (let i = 0; i <= horizontalDivisions; i += 1) {
		const y = (i / horizontalDivisions) * height;
		ctx.beginPath();
		ctx.moveTo(0, y);
		ctx.lineTo(width, y);
		ctx.stroke();
	}

	ctx.restore();
}

export function startWaveformRenderer(
	canvas: HTMLCanvasElement,
	getPoints: WaveformFrameProvider,
	options: RendererOptions = {}
): () => void {
	const lineColor = options.lineColor ?? "#22d3ee";
	const gridColor = options.gridColor ?? "rgba(148, 163, 184, 0.15)";
	const sweepDurationMs = options.sweepDurationMs ?? 5000;
	const yMin = options.yMin ?? 20;
	const yMax = options.yMax ?? 200;

	const ctx = canvas.getContext("2d");
	if (!ctx) {
		return () => {
			// No-op cleanup when canvas context is unavailable.
		};
	}

	resizeCanvas(canvas);

	let rafId = 0;

	const onResize = () => {
		resizeCanvas(canvas);
	};

	window.addEventListener("resize", onResize);

	const draw = (timestamp: number) => {
		const dpr = window.devicePixelRatio || 1;
		const width = canvas.width / dpr;
		const height = canvas.height / dpr;

		ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
		ctx.clearRect(0, 0, width, height);

		drawGrid(ctx, width, height, gridColor);

		const points = getPoints();
		if (points.length < 2) {
			rafId = window.requestAnimationFrame(draw);
			return;
		}

		const phase = (timestamp % sweepDurationMs) / sweepDurationMs;
		const offset = Math.floor(phase * points.length);

		ctx.beginPath();
		ctx.lineWidth = 2;
		ctx.strokeStyle = lineColor;

		for (let x = 0; x < width; x += 1) {
			const normalizedX = x / Math.max(1, width - 1);
			const sampleIdx = (offset + Math.floor(normalizedX * points.length)) % points.length;
			const pressure = points[sampleIdx].pressure;
			const clamped = Math.max(yMin, Math.min(yMax, pressure));
			const y = height - ((clamped - yMin) / (yMax - yMin)) * height;

			if (x === 0) {
				ctx.moveTo(x, y);
			} else {
				ctx.lineTo(x, y);
			}
		}

		ctx.stroke();

		const sweepX = phase * width;
		ctx.beginPath();
		ctx.strokeStyle = "rgba(34, 211, 238, 0.6)";
		ctx.lineWidth = 1;
		ctx.moveTo(sweepX, 0);
		ctx.lineTo(sweepX, height);
		ctx.stroke();

		rafId = window.requestAnimationFrame(draw);
	};

	rafId = window.requestAnimationFrame(draw);

	return () => {
		window.cancelAnimationFrame(rafId);
		window.removeEventListener("resize", onResize);
	};
}
