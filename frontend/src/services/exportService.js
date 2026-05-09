import api from "./api";
export const exportBooth = async (boothNumber) => {
  const res = await api.get(`/export/booth/${boothNumber}`, { responseType: "blob" });
  const url = window.URL.createObjectURL(new Blob([res.data]));
  const a = document.createElement("a");
  a.href = url;
  a.download = `booth_${boothNumber}.db`;
  a.click();
  URL.revokeObjectURL(url);
};
