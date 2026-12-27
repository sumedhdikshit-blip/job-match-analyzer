import re
from fastapi import FastAPI, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pypdf import PdfReader

SKILLS = {
    "python": ["python"],
    "java": ["java"],
    "sql": ["sql", "mysql"],
    "excel": ["excel"],
    "git": ["git", "github"],
    "html": ["html"],
    "css": ["css"],
    "javascript": ["javascript", "js"],
    "react": ["react", "reactjs", "react.js"],
    "fastapi": ["fastapi"],
    "power bi": ["power bi", "powerbi"],
    "machine learning": ["machine learning", "ml"],
}

app = FastAPI()

# Allow the React page (port 5173) to talk to this backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class AnalyzeRequest(BaseModel):
    resume: str
    job: str

def find_skills(text):
    text = text.lower()
    found = set()
    for skill, names in SKILLS.items():
        for name in names:
            if re.search(r"(?<!\w)" + re.escape(name) + r"(?!\w)", text):
                found.add(skill)
    return found

@app.post("/analyze")
def analyze(data: AnalyzeRequest):
    resume_skills = find_skills(data.resume)
    job_skills = find_skills(data.job)
    matched = resume_skills & job_skills
    missing = job_skills - resume_skills
    score = round(len(matched) / len(job_skills) * 100) if job_skills else 0
    return {"score": score, "matched": sorted(matched), "missing": sorted(missing)}

@app.post("/extract")
def extract(file: UploadFile):
    try:
        reader = PdfReader(file.file)
        text = "\n".join(page.extract_text() or "" for page in reader.pages)
    except Exception:
        raise HTTPException(400, "Could not read this PDF")
    return {"text": text}
