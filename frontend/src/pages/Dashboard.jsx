import React, { useEffect, useState } from "react";
import { getDashboard } from "../services/statsService";
import StatisticsCards from "../components/shared/StatisticsCards.jsx";

export default function Dashboard() {
  const [stats, setStats] = useState(null);
  useEffect(() => { getDashboard().then(setStats); }, []);
  if (!stats) return <div>Loading…</div>;
  return (
    <div>
      <h2 className="text-xl font-semibold mb-4">Dashboard</h2>
      <StatisticsCards stats={stats} />
      <h3 className="mt-6 mb-2 font-semibold">Booth-wise distribution</h3>
      <ul className="bg-white rounded shadow p-3">
        {stats.by_booth.map((b, i) => (
          <li key={i} className="flex justify-between border-b py-1">
            <span>Booth {b.booth_number}</span><span>{b.c}</span>
          </li>
        ))}
      </ul>
    </div>
  );
}
