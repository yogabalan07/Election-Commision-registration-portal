import React, { createContext, useState, useCallback } from "react";
export const NotificationContext = createContext(null);
export function NotificationProvider({ children }) {
  const [items, setItems] = useState([]);
  const notify = useCallback((msg, type = "info") => {
    const id = Date.now();
    setItems((s) => [...s, { id, msg, type }]);
    setTimeout(() => setItems((s) => s.filter((i) => i.id !== id)), 3000);
  }, []);
  return (
    <NotificationContext.Provider value={{ notify }}>
      {children}
      <div style={{ position: "fixed", top: 16, right: 16 }}>
        {items.map((i) => (
          <div key={i.id} style={{ background: "#222", color: "#fff", padding: 8, marginBottom: 4 }}>
            {i.msg}
          </div>
        ))}
      </div>
    </NotificationContext.Provider>
  );
}
