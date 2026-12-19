# NetraHazir — Intelligent AI Attendance System

Live demo: https://netrahazir-attendance.streamlit.app  
Landing page: https://netrahazir-landing.vercel.app

AI-powered classroom attendance app built with **Streamlit**, **Supabase**, **dlib** face recognition, and **Resemblyzer** voice verification.

Built by **Vishal Sahani**.

## Features
- Teacher registration, login, subject management, and QR/join-code sharing
- Student FaceID login, profile registration, optional voice enrollment, and quick enrollment (`?join-code=CODE`)
- Multi-photo classroom face attendance analysis and voice attendance verification
- Timestamped attendance records sorted newest-first (`Asia/Kolkata`)

## Requirements
- Python 3.12
- System packages on Linux (`packages.txt`): `build-essential`, `git`, `libsndfile1`, `ffmpeg`
- A Supabase project with the required tables (`teachers`, `students`, `subjects`, `subject_students`, `attendance_logs`)

## Configuration
Set these in `.streamlit/secrets.toml` locally or in Streamlit Community Cloud **App settings → Secrets** (never commit secrets):

```toml
SUPABASE_URL = "https://your-project-ref.supabase.co"
SUPABASE_KEY = "your-supabase-publishable-key"
APP_URL = "https://your-app-url"
```

See `.env.example` for placeholder variable names.

## Run Locally
```bash
python -m venv .venv
# Windows: .venv\Scripts\activate  |  macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
streamlit run app.py
```

## Deploy
Deploy directly to **Streamlit Community Cloud** with entry point `app.py` and the three secrets above configured.
