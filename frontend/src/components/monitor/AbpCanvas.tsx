import { useEffect, useRef } from "react";

import { startWaveformRenderer } from "../../canvas/drawAbpWaveform";
import type { ABPSample } from "../../types/abp";

type AbpCanvasProps = {
  samples: ABPSample[];
};

export default function AbpCanvas({ samples }: AbpCanvasProps) {
  const canvasRef = useRef<HTMLCanvasElement | null>(null);
  const samplesRef = useRef(samples);

  samplesRef.current = samples;

  useEffect(() => {
    if (!canvasRef.current) {
      return;
    }

    return startWaveformRenderer(canvasRef.current, () => samplesRef.current, {
      lineColor: "#22d3ee",
      yMin: 20,
      yMax: 220,
      sweepDurationMs: 5000,
    });
  }, []);

  return <canvas ref={canvasRef} className="h-64 w-full rounded-md bg-slate-950" />;
}
