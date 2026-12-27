# AI-Powered Job Match & Skill-Gap Analyzer

A web app that compares a resume with a job description and shows the match score, matched skills and missing skills.

## Features
- Upload a PDF resume or paste its text
- Match score
- Matched and missing skills

## Tech Stack
React (Vite), FastAPI (Python), pypdf

## Run Locally

Backend:

    cd backend
    python -m pip install fastapi uvicorn pypdf python-multipart
    python -m uvicorn app:app --reload

Frontend (new terminal):

    cd frontend
    npm install
    npm run dev

## Status
In development. Skills are currently found by keyword matching; AI matching is planned.
