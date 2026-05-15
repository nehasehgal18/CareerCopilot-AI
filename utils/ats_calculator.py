from utils.skill_extractor import extract_skills

def missing_skills(resume_text, jd_text):

    resume_skills = extract_skills(resume_text)

    jd_skills = extract_skills(jd_text)

    missing = list(set(jd_skills) - set(resume_skills))

    return missing