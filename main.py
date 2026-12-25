import re
from pathlib import Path

# Each skill, with the different ways people write it
SKILLS = {
    "python": ["python"],
    "java": ["java"],
    "sql": ["sql", "mysql"],
    "excel": ["excel"],
    "git": ["git", "github"],
    "html": ["html"],
    "css": ["css"],
    "javascript": ["javascript", "js"],
    "power bi": ["power bi", "powerbi"],
    "machine learning": ["machine learning", "ml"],
}

def find_skills(text):
    text = text.lower()
    found = set()
    for skill, names in SKILLS.items():
        for name in names:
            # match whole words only, so "git" is not found inside "digital"
            if re.search(r"(?<!\w)" + re.escape(name) + r"(?!\w)", text):
                found.add(skill)
    return found

def read_file(name):
    path = Path(__file__).parent / name
    return path.read_text(encoding="utf-8-sig", errors="ignore")

resume_skills = find_skills(read_file("resume.txt"))
job_skills = find_skills(read_file("job.txt"))

matched = resume_skills & job_skills   # in both
missing = job_skills - resume_skills   # only in the job

print("Matched:", sorted(matched))
print("Missing:", sorted(missing))

if job_skills:
    score = round(len(matched) / len(job_skills) * 100)
    print(f"Match score: {score}%")
else:
    print("No known skills found in the job description.")
