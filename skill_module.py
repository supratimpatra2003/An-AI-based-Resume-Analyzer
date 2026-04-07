SKILLS_DB = ["python", "java", "sql", "machine learning", "aws", "docker"]

def extract_skills(text):
    text = text.lower()
    return [skill for skill in SKILLS_DB if skill in text]

def skill_gap(resume, job):
    resume_skills = set(extract_skills(resume))
    job_skills = set(extract_skills(job))

    missing = job_skills - resume_skills
    matched = resume_skills & job_skills

    return list(matched), list(missing)
