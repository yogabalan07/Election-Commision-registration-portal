import React, { useState } from "react";
import { exportBooth } from "../../services/exportService";
export default function ExportModal() {
  const [b, setB] = useState("");
  return (
    <div className="bg-white p-4 rounded shadow max-w-sm">
      <h3 className="font-semibold mb-2">Export Booth Database</h3>
      <input className="border p-2 rounded w-full mb-2" placeholder="Booth Number"
             value={b} onChange={e => setB(e.target.value)} />
      <button className="bg-blue-700 text-white px-3 py-1 rounded"
              onClick={() => exportBooth(b)}>Download .db</button>
    </div>
  );
}
