CREATE TABLE IF NOT EXISTS audit_logs (
  id INTEGER PRIMARY KEY AUTOINCREMENT, user_id INTEGER, username TEXT,
  action TEXT, target_table TEXT, target_id INTEGER, ip_address TEXT,
  details TEXT, timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP);
