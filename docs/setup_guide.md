# Development Setup Guide

Follow these steps to set up the Academia-Industry Collaboration Portal locally.

## Prerequisites
- Node.js (v18+)
- Python (v3.9+)
- PostgreSQL

## 1. Environment Setup
Copy the `.env.example` file to create your local `.env` file:
```bash
cp .env.example .env
```
Update the `DATABASE_URL` with your local PostgreSQL credentials.

## 2. Backend Setup (FastAPI)
Navigate to the root directory and create a virtual environment:
```bash
python -m venv venv
```

Activate the virtual environment:
- **Windows:** `venv\Scripts\activate`
- **macOS/Linux:** `source venv/bin/activate`

Install dependencies:
```bash
pip install -r backend/requirements.txt
```

Run the backend development server:
```bash
uvicorn backend.main:app --reload
```
The API will be available at `http://127.0.0.1:8000`.

## 3. Frontend Setup (React/Vite)
Navigate to the frontend folder:
```bash
cd frontend
```

Install dependencies:
```bash
npm install
```

Start the frontend development server:
```bash
npm run dev
```
The frontend will be available at `http://localhost:5173`.

## 4. ML Module Setup
To test or use the AI/ML matching modules, install the ML requirements in your virtual environment:
```bash
pip install -r ml/requirements.txt
```
