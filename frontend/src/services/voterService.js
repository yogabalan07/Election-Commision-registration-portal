import api from "./api";
export const createVoter = (payload) => api.post("/voters/", payload).then(r => r.data);
export const listVoters = (params) => api.get("/voters/", { params }).then(r => r.data);
export const getVoter = (id) => api.get(`/voters/${id}`).then(r => r.data);
export const updateVoter = (id, payload) => api.put(`/voters/${id}`, payload).then(r => r.data);
export const deleteVoter = (id) => api.delete(`/voters/${id}`).then(r => r.data);
