import { useEffect, useRef } from "react";
export default function useWebSocket(url, onMessage) {
  const wsRef = useRef(null);
  useEffect(() => {
    if (!url) return;
    const ws = new WebSocket(url);
    wsRef.current = ws;
    ws.onmessage = (e) => onMessage && onMessage(e.data);
    return () => ws.close();
  }, [url]); // eslint-disable-line
}
