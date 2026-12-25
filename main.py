import re

# Each skill, with the different ways people write it
SKILLS = {
    "python": ["python"],
    "sql": ["sql"],
    "excel": ["excel"],
    "git": ["git"],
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

resume = "I know Python, SQL, Excel and Git."
job = "We need Python, SQL, Power BI and ML."

resume_skills = find_skills(resume)
job_skills = find_skills(job)

matched = resume_skills & job_skills   # in both
missing = job_skills - resume_skills   # only in the job

print("Matched:", sorted(matched))
print("Missing:", sorted(missing))