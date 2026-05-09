import React, { useEffect, useState } from "react";
import api from "../../services/api";

export default function UserManagement() {
  const [users, setUsers] = useState([]);
  const [form, setForm] = useState({ username: "", password: "", role: "registrar", full_name: "" });

  const load = () => api.get("/users/").then(r => setUsers(r.data));
  useEffect(() => { load(); }, []);

  const submit = async (e) => {
    e.preventDefault();
    await api.post("/users/", form);
    setForm({ username: "", password: "", role: "registrar", full_name: "" });
    load();
  };

  return (
    <div>
      <h2 className="text-xl font-semibold mb-4">User Management</h2>
      <form onSubmit={submit} className="grid grid-cols-5 gap-2 mb-6 bg-white p-3 rounded shadow">
        <input className="border p-2 rounded" placeholder="Username" value={form.username}
               onChange={e => setForm({ ...form, username: e.target.value })} />
        <input className="border p-2 rounded" type="password" placeholder="Password" value={form.password}
               onChange={e => setForm({ ...form, password: e.target.value })} />
        <input className="border p-2 rounded" placeholder="Full Name" value={form.full_name}
               onChange={e => setForm({ ...form, full_name: e.target.value })} />
        <select className="border p-2 rounded" value={form.role}
                onChange={e => setForm({ ...form, role: e.target.value })}>
          <option value="registrar">Registrar</option>
          <option value="approver">Approver</option>
          <option value="admin">Admin</option>
        </select>
        <button className="bg-blue-700 text-white rounded">Add User</button>
      </form>
      <table className="w-full bg-white rounded shadow">
        <thead className="bg-gray-100">
          <tr><th className="p-2 text-left">Username</th><th>Role</th><th>Name</th><th>Active</th></tr>
        </thead>
        <tbody>
          {users.map(u => (
            <tr key={u.id} className="border-t">
              <td className="p-2">{u.username}</td><td>{u.role}</td>
              <td>{u.full_name}</td><td>{u.active ? "Yes" : "No"}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </div>
  );
}
