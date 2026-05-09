import React, { useEffect, useState } from "react";
import { listVoters } from "../../services/voterService";
export default function RecentRegistrations() {
  const [rows, setRows] = useState([]);
  useEffect(() => { listVoters().then(setRows); }, []);
  return <div>{rows.length} recent registrations</div>;
}
