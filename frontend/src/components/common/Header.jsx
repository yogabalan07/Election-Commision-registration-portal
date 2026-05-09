import React from "react";
import useAuth from "../../hooks/useAuth";
export default function Header() {
  const { user, logout } = useAuth();
  return (
    <header className="bg-blue-800 text-white p-4 flex justify-between items-center">
      <h1 className="text-lg font-semibold">Election Commission Registration Portal</h1>
      {user && (
        <div className="flex items-center gap-3">
          <span>{user.full_name || user.username} ({user.role})</span>
          <button onClick={logout} className="bg-blue-900 px-3 py-1 rounded">Logout</button>
        </div>
      )}
    </header>
  );
}
