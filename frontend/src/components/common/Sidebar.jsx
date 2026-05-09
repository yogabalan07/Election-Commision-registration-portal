import React from "react";
import { NavLink } from "react-router-dom";
import useAuth from "../../hooks/useAuth";

export default function Sidebar() {
  const { user } = useAuth();
  if (!user) return null;
  const link = "block px-4 py-2 rounded hover:bg-blue-100";
  const active = ({ isActive }) => isActive ? `${link} bg-blue-200 font-semibold` : link;
  return (
    <aside className="w-56 bg-white border-r min-h-screen p-3">
      <NavLink to="/" className={active}>Dashboard</NavLink>
      <NavLink to="/voters" className={active}>Voters</NavLink>
      {(user.role === "registrar" || user.role === "admin") &&
        <NavLink to="/register" className={active}>Register Voter</NavLink>}
      {(user.role === "approver" || user.role === "admin") &&
        <NavLink to="/approvals" className={active}>Pending Approvals</NavLink>}
      {user.role === "admin" && <>
        <NavLink to="/users" className={active}>Users</NavLink>
        <NavLink to="/export" className={active}>Export Booth</NavLink>
        <NavLink to="/audit" className={active}>Audit Logs</NavLink>
      </>}
      <NavLink to="/reports" className={active}>Reports</NavLink>
      <NavLink to="/settings" className={active}>Settings</NavLink>
    </aside>
  );
}
