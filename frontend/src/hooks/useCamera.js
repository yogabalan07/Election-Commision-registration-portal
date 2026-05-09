import { useRef, useState, useEffect } from "react";
export default function useCamera() {
  const videoRef = useRef(null);
  const [stream, setStream] = useState(null);
  const [error, setError] = useState(null);

  const start = async () => {
    try {
      const s = await navigator.mediaDevices.getUserMedia({ video: true });
      setStream(s);
      if (videoRef.current) videoRef.current.srcObject = s;
    } catch (e) { setError(e.message); }
  };
  const stop = () => {
    stream && stream.getTracks().forEach((t) => t.stop());
    setStream(null);
  };
  useEffect(() => () => stop(), []); // eslint-disable-line
  return { videoRef, start, stop, error, active: !!stream };
}
