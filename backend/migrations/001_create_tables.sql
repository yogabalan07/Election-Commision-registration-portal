-- See utils/database.py init_db for full schema
CREATE TABLE IF NOT EXISTS users (id INTEGER PRIMARY KEY AUTOINCREMENT, username TEXT UNIQUE, password_hash TEXT, role TEXT);
CREATE TABLE IF NOT EXISTS booths (id INTEGER PRIMARY KEY AUTOINCREMENT, booth_number TEXT UNIQUE, name TEXT, constituency TEXT, address TEXT);
CREATE TABLE IF NOT EXISTS voters (id INTEGER PRIMARY KEY AUTOINCREMENT, full_name TEXT, aadhaar TEXT UNIQUE, phone TEXT, age INTEGER, gender TEXT, address TEXT, constituency TEXT, booth_number TEXT, status TEXT DEFAULT 'pending');
