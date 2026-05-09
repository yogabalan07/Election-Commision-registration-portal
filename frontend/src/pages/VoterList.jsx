import React, { useEffect, useState } from "react";
import { listVoters } from "../services/voterService";
import VoterTable from "../components/shared/VoterTable.jsx";

export default function VoterList() {
  const [rows, setRows] = useState([]);
  const [status, setStatus] = useState("");
  useEffect(() => { listVoters({ status: status || undefined }).then(setRows); }, [status]);
  return (
    <div>
      <h2 className="text-xl font-semibold mb-4">Voters</h2>
      <select value={status} onChange={e => setStatus(e.target.value)} className="border p-2 rounded mb-3">
        <option value="">All</option>
        <option value="pending">Pending</option>
        <option value="approved">Approved</option>
        <option value="rejected">Rejected</option>
      </select>
      <VoterTable rows={rows} />
    </div>
  );
}
