from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

from utils.skill_extractor import extract_skills

model = SentenceTransformer('all-MiniLM-L6-v2')


def calculate_similarity(resume_text, jd_text):

    # ---------- Semantic Similarity ---------- #

    embeddings = model.encode([
        resume_text,
        jd_text
    ])

    semantic_score = cosine_similarity(
        [embeddings[0]],
        [embeddings[1]]
    )[0][0] * 100

    # ---------- Skill Match ---------- #

    resume_skills = extract_skills(resume_text)

    jd_skills = extract_skills(jd_text)

    matched_skills = set(resume_skills).intersection(set(jd_skills))

    if len(jd_skills) > 0:

        skill_score = (
            len(matched_skills) / len(jd_skills)
        ) * 100

    else:

        skill_score = 0

    # ---------- Final ATS Score ---------- #

    final_score = (
        0.7 * semantic_score
        +
        0.3 * skill_score
    )

    return round(final_score, 2)