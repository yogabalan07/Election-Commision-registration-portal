import api from "./api";
export const listPending = () => api.get("/approval/pending").then(r => r.data);
export const approveVoter = (id) => api.post(`/approval/${id}/approve`).then(r => r.data);
export const rejectVoter = (id, reason) => api.post(`/approval/${id}/reject`, { reason }).then(r => r.data);
