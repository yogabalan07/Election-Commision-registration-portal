import React from "react";
export default function StatisticsCards({ stats }) {
  const Card = ({ label, value, color }) => (
    <div className={`p-4 rounded shadow text-white ${color}`}>
      <div className="text-sm opacity-80">{label}</div>
      <div className="text-2xl font-bold">{value}</div>
    </div>
  );
  return (
    <div className="grid grid-cols-4 gap-4">
      <Card label="Total" value={stats.total} color="bg-blue-700" />
      <Card label="Pending" value={stats.pending} color="bg-yellow-600" />
      <Card label="Approved" value={stats.approved} color="bg-green-700" />
      <Card label="Rejected" value={stats.rejected} color="bg-red-700" />
    </div>
  );
}
