# Election Commission Registration Portal

Centralized web-based voter registration with biometric face capture and
multi-role access control (Admin / Registrar / Approver).

## Stack
- Backend: Python Flask + SQLite + face_recognition
- Frontend: React (Vite) + Tailwind CSS
- Auth: JWT (flask-jwt-extended)

## Quick Start

### Backend
```bash
cd backend
python -m venv venv && source venv/bin/activate   # Windows: venv\Scripts\activate
pip install -r requirements.txt
python run.py
```
Default admin login: `admin / admin123`

### Frontend
```bash
cd frontend
npm install
npm run dev
```
Visit http://localhost:3000

## Features
- Three roles: Admin, Registrar, Approver
- Live webcam face capture & 128-d encoding (face_recognition)
- Two-step approval workflow
- Booth-wise SQLite export for offline Raspberry Pi verifiers
- Real-time dashboard with statistics
- Complete audit logging

## Project Structure
See the directory tree in the project documentation.
