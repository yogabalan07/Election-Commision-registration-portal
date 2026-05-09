import { useRef } from "react";
export default function useFaceCapture(videoRef) {
  const canvasRef = useRef(document.createElement("canvas"));
  const capture = () => {
    const v = videoRef.current;
    if (!v) return null;
    const c = canvasRef.current;
    c.width = v.videoWidth; c.height = v.videoHeight;
    c.getContext("2d").drawImage(v, 0, 0);
    return c.toDataURL("image/jpeg", 0.9);
  };
  return { capture };
}
