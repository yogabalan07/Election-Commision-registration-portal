import api from "./api";
export const getDashboard = () => api.get("/stats/dashboard").then(r => r.data);
export const getAuditLogs = () => api.get("/stats/audit").then(r => r.data);
