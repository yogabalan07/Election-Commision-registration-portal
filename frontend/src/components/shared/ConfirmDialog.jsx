import React from "react";
export default function ConfirmDialog({ open, message, onConfirm, onCancel }) {
  if (!open) return null;
  return (
    <div className="fixed inset-0 bg-black/40 flex items-center justify-center">
      <div className="bg-white p-4 rounded shadow max-w-sm">
        <p>{message}</p>
        <div className="mt-3 flex gap-2 justify-end">
          <button onClick={onCancel} className="px-3 py-1 border rounded">Cancel</button>
          <button onClick={onConfirm} className="px-3 py-1 bg-blue-700 text-white rounded">Confirm</button>
        </div>
      </div>
    </div>
  );
}
