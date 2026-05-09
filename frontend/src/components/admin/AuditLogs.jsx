import React, { useEffect, useState } from "react";
import { getAuditLogs } from "../../services/statsService";

export default function AuditLogs() {
  const [logs, setLogs] = useState([]);
  useEffect(() => { getAuditLogs().then(setLogs); }, []);
  return (
    <div>
      <h2 className="text-xl font-semibold mb-4">Audit Logs</h2>
      <table className="w-full bg-white rounded shadow text-sm">
        <thead className="bg-gray-100">
          <tr><th className="p-2 text-left">Time</th><th>User</th><th>Action</th><th>Target</th><th>IP</th><th>Details</th></tr>
        </thead>
        <tbody>
          {logs.map(l => (
            <tr key={l.id} className="border-t">
              <td className="p-2">{l.timestamp}</td><td>{l.username}</td><td>{l.action}</td>
              <td>{l.target_table}#{l.target_id}</td><td>{l.ip_address}</td><td>{l.details}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
