import React from "react";
export default function RoleSelector({ value, onChange }) {
  return (
    <select value={value} onChange={(e) => onChange(e.target.value)} className="border rounded p-2">
      <option value="registrar">Registrar</option>
      <option value="approver">Approver</option>
      <option value="admin">Administrator</option>
    </select>
  );
}
