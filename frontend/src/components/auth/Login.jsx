import React, { useState } from "react";
import { useNavigate } from "react-router-dom";
import useAuth from "../../hooks/useAuth";

export default function Login() {
  const { login } = useAuth();
  const navigate = useNavigate();
  const [form, setForm] = useState({ username: "admin", password: "admin123" });
  const [err, setErr] = useState("");

  const submit = async (e) => {
    e.preventDefault();
    try { await login(form.username, form.password); navigate("/"); }
    catch (ex) { setErr(ex.response?.data?.error || "Login failed"); }
  };

  return (
    <div className="min-h-screen flex items-center justify-center bg-blue-50">
      <form onSubmit={submit} className="bg-white p-8 rounded-lg shadow w-96">
        <h2 className="text-2xl font-bold mb-6 text-blue-800">EC Portal Login</h2>
        {err && <div className="mb-3 text-red-600 text-sm">{err}</div>}
        <label className="block mb-2 text-sm">Username</label>
        <input className="w-full border p-2 rounded mb-3"
               value={form.username} onChange={(e) => setForm({ ...form, username: e.target.value })} />
        <label className="block mb-2 text-sm">Password</label>
        <input type="password" className="w-full border p-2 rounded mb-4"
               value={form.password} onChange={(e) => setForm({ ...form, password: e.target.value })} />
        <button className="w-full bg-blue-700 text-white py-2 rounded hover:bg-blue-800">Sign In</button>
        <p className="text-xs mt-3 text-gray-500">Default: admin / admin123</p>
      </form>
    </div>
  );
}
