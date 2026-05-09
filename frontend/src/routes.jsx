import React from "react";
import { Routes, Route, Navigate } from "react-router-dom";
import Login from "./components/auth/Login.jsx";
import ProtectedRoute from "./components/auth/ProtectedRoute.jsx";
import Dashboard from "./pages/Dashboard.jsx";
import VoterList from "./pages/VoterList.jsx";
import Reports from "./pages/Reports.jsx";
import ExportPage from "./pages/ExportPage.jsx";
import Settings from "./pages/Settings.jsx";
import VoterRegistrationForm from "./components/registrar/VoterRegistrationForm.jsx";
import PendingApprovals from "./components/approver/PendingApprovals.jsx";
import UserManagement from "./components/admin/UserManagement.jsx";
import AuditLogs from "./components/admin/AuditLogs.jsx";

export default function AppRoutes() {
  return (
    <Routes>
      <Route path="/login" element={<Login />} />
      <Route element={<ProtectedRoute />}>
        <Route path="/" element={<Dashboard />} />
        <Route path="/voters" element={<VoterList />} />
        <Route path="/register" element={<VoterRegistrationForm />} />
        <Route path="/approvals" element={<PendingApprovals />} />
        <Route path="/users" element={<UserManagement />} />
        <Route path="/audit" element={<AuditLogs />} />
        <Route path="/reports" element={<Reports />} />
        <Route path="/export" element={<ExportPage />} />
        <Route path="/settings" element={<Settings />} />
      </Route>
      <Route path="*" element={<Navigate to="/" />} />
    </Routes>
  );
}
