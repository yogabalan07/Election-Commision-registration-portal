import React, { useEffect } from "react";
import useCamera from "../../hooks/useCamera";
import useFaceCapture from "../../hooks/useFaceCapture";

export default function FaceCapture({ onCapture }) {
  const { videoRef, start, stop, active, error } = useCamera();
  const { capture } = useFaceCapture(videoRef);

  useEffect(() => () => stop(), []); // eslint-disable-line

  const snap = () => {
    const data = capture();
    if (data) onCapture(data);
  };

  return (
    <div className="border rounded p-3 bg-white">
      <video ref={videoRef} autoPlay muted className="w-full max-w-sm bg-black rounded" />
      {error && <div className="text-red-600 text-sm">{error}</div>}
      <div className="mt-2 flex gap-2">
        {!active
          ? <button type="button" onClick={start} className="bg-blue-700 text-white px-3 py-1 rounded">Start Camera</button>
          : <>
              <button type="button" onClick={snap} className="bg-green-700 text-white px-3 py-1 rounded">Capture</button>
              <button type="button" onClick={stop} className="bg-gray-600 text-white px-3 py-1 rounded">Stop</button>
            </>}
      </div>
    </div>
  );
}
