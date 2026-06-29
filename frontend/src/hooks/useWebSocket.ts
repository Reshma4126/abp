import { useEffect, useRef, useState } from "react";

import { ABPWebSocketClient } from "../services/wsClient";
import type { WaveformResponse, WebSocketWaveformMessage } from "../types/abp";

type UseWebSocketResult = {
  isConnected: boolean;
};

export function useWebSocket(onWaveform: (waveform: WaveformResponse) => void): UseWebSocketResult {
  const [isConnected, setIsConnected] = useState(false);
  const onWaveformRef = useRef(onWaveform);

  onWaveformRef.current = onWaveform;

  useEffect(() => {
    const client = new ABPWebSocketClient();

    client.connect((message: WebSocketWaveformMessage) => {
      setIsConnected(true);
      onWaveformRef.current(message.payload);
    });

    return () => {
      setIsConnected(false);
      client.disconnect();
    };
  }, []);

  return { isConnected };
}
