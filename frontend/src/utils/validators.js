export const isAadhaar = (v) => /^\d{12}$/.test(v || "");
export const isPhone = (v) => /^[6-9]\d{9}$/.test(v || "");
export const isEmail = (v) => !v || /^[^@\s]+@[^@\s]+\.[^@\s]+$/.test(v);
