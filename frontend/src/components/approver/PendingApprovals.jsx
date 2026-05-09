import React, { useEffect, useState } from "react";
import { listPending, approveVoter, rejectVoter } from "../../services/approvalService";
import { getVoter } from "../../services/voterService";

export default function PendingApprovals() {
  const [rows, setRows] = useState([]);
  const [active, setActive] = useState(null);

  const load = () => listPending().then(setRows);
  useEffect(() => { load(); }, []);

  const open = async (id) => setActive(await getVoter(id));
  const approve = async (id) => { await approveVoter(id); setActive(null); load(); };
  const reject = async (id) => {
    const reason = prompt("Reason?") || "";
    await rejectVoter(id, reason); setActive(null); load();
  };

  return (
    <div className="grid grid-cols-2 gap-4">
      <div>
        <h2 className="text-xl font-semibold mb-3">Pending ({rows.length})</h2>
        <ul className="bg-white rounded shadow divide-y">
          {rows.map(r => (
            <li key={r.id} className="p-3 flex justify-between">
              <div><b>{r.full_name}</b> — {r.aadhaar}</div>
              <button className="text-blue-700" onClick={() => open(r.id)}>Review</button>
            </li>
          ))}
        </ul>
      </div>
      <div>
        {active && (
          <div className="bg-white rounded shadow p-4">
            <h3 className="font-semibold text-lg mb-2">{active.full_name}</h3>
            {active.face_image && <img src={active.face_image} alt="face" className="w-48 rounded mb-2" />}
            <p>Aadhaar: {active.aadhaar}</p>
            <p>Age: {active.age} | {active.gender}</p>
            <p>Booth: {active.booth_number} ({active.constituency})</p>
            <p>Address: {active.address}</p>
            <div className="mt-3 flex gap-2">
              <button className="bg-green-700 text-white px-3 py-1 rounded" onClick={() => approve(active.id)}>Approve</button>
              <button className="bg-red-700 text-white px-3 py-1 rounded" onClick={() => reject(active.id)}>Reject</button>
            </div>
          </div>
        )}
      </div>
    </div>
  );
}
