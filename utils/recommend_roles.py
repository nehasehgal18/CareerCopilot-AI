from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer('all-MiniLM-L6-v2')

roles = [
    "Data Analyst",
    "Data Scientist",
    "Machine Learning Engineer",
    "Business Analyst",
    "Data Engineer",
    "BI Analyst",
    "Python Developer",
    "Software Developer",
    "Backend Developer",
    "Frontend Developer",
    "Cloud Engineer",
    " Devops Engineer",
    "AI Engineer",
    "Full stack Developer",
    "ML Engineer",
    "GenAI Engineer"

]


def recommend_roles(resume_text):

    embeddings = model.encode(
        [resume_text] + roles
    )

    resume_embedding = embeddings[0]
    role_embeddings = embeddings[1:]

    scores = cosine_similarity(
        [resume_embedding],
        role_embeddings
    )[0]

    ranked = sorted(
        zip(roles, scores),
        key=lambda x: x[1],
        reverse=True
    )

    return ranked[:3]