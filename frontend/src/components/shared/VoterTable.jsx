import React from "react";
export default function VoterTable({ rows }) {
  return (
    <table className="w-full bg-white rounded shadow text-sm">
      <thead className="bg-gray-100">
        <tr>
          <th className="p-2 text-left">Name</th><th>Aadhaar</th><th>Booth</th><th>Status</th>
        </tr>
      </thead>
      <tbody>
        {rows.map(r => (
          <tr key={r.id} className="border-t">
            <td className="p-2">{r.full_name}</td><td>{r.aadhaar}</td>
            <td>{r.booth_number}</td><td>{r.status}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}
