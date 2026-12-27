import re
from fastapi import FastAPI, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from pypdf import PdfReader

# Each skill, with the different ways people write it
SKILLS = {
    "python": ["python"],
    "java": ["java"],
    "c": ["c"],
    "c++": ["c++", "cpp"],
    "sql": ["sql", "mysql"],
    "excel": ["excel"],
    "git": ["git", "github"],
    "html": ["html"],
    "css": ["css"],
    "javascript": ["javascript", "js"],
    "react": ["react", "reactjs", "react.js"],
    "node.js": ["node.js", "nodejs"],
    "mongodb": ["mongodb"],
    "docker": ["docker"],
    "fastapi": ["fastapi"],
    "power bi": ["power bi", "powerbi"],
    "machine learning": ["machine learning", "ml"],
}

# Where to start learning each skill
STUDY_LINKS = {
    "python": "https://docs.python.org/3/tutorial/",
    "java": "https://dev.java/learn/",
    "c": "https://www.w3schools.com/c/",
    "c++": "https://www.learncpp.com/",
    "sql": "https://www.w3schools.com/sql/",
    "excel": "https://support.microsoft.com/excel",
    "git": "https://git-scm.com/book/en/v2",
    "html": "https://developer.mozilla.org/en-US/docs/Web/HTML",
    "css": "https://developer.mozilla.org/en-US/docs/Web/CSS",
    "javascript": "https://developer.mozilla.org/en-US/docs/Web/JavaScript/Guide",
    "react": "https://react.dev/learn",
    "node.js": "https://nodejs.org/en/learn",
    "mongodb": "https://learn.mongodb.com/",
    "docker": "https://docs.docker.com/get-started/",
    "fastapi": "https://fastapi.tiangolo.com/tutorial/",
    "power bi": "https://learn.microsoft.com/en-us/training/powerplatform/power-bi",
    "machine learning": "https://developers.google.com/machine-learning/crash-course",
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

def skill_pattern(name):
    if name == "c":
        # "c" is one letter, so only count it in a list or before "programming"
        return r"(?<![\w.&-])c(?=[ \t]*(?:[,/|;)]|\r?$)|[ \t]+(?:and|programming|language)\b)"
    if name == "js":
        # do not count the "js" inside "node.js"
        return r"(?<!\w)(?<!\w\.)js(?!\w)"
    # match whole words only, so "git" is not found inside "digital"
    return r"(?<!\w)" + re.escape(name) + r"(?!\w)"

def find_skills(text):
    text = text.lower()
    found = set()
    for skill, names in SKILLS.items():
        for name in names:
            if re.search(skill_pattern(name), text, re.MULTILINE):
                found.add(skill)
    return found

@app.post("/analyze")
def analyze(data: AnalyzeRequest):
    resume_skills = find_skills(data.resume)
    job_skills = find_skills(data.job)
    matched = resume_skills & job_skills
    missing = job_skills - resume_skills
    score = round(len(matched) / len(job_skills) * 100) if job_skills else 0
    links = {skill: STUDY_LINKS[skill] for skill in missing}
    return {"score": score, "matched": sorted(matched), "missing": sorted(missing), "links": links}

@app.post("/extract")
def extract(file: UploadFile):
    try:
        reader = PdfReader(file.file)
        text = "\n".join(page.extract_text() or "" for page in reader.pages)
    except Exception:
        raise HTTPException(400, "Could not read this PDF")
    return {"text": text}
