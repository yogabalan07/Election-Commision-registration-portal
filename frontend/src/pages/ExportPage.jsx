import React from "react";
import ExportModal from "../components/shared/ExportModal.jsx";
export default function ExportPage() {
  return (
    <div>
      <h2 className="text-xl font-semibold mb-4">Export Booth Database</h2>
      <ExportModal />
    </div>
  );
}
