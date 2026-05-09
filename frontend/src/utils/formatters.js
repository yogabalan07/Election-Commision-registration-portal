export const fmtDate = (d) => new Date(d).toLocaleString();
export const fmtNumber = (n) => new Intl.NumberFormat().format(n);
