skills_list = [
    "python",
    "sql",
    "power bi",
    "tableau",
    "excel",
    "aws",
    "tensorflow",
    "docker",
    "airflow",
    "snowflake",
    "pandas",
    "numpy",
    "machine learning",
    "deep learning",
    "nlp"
]

def extract_skills(text):

    text = text.lower()

    detected_skills = []

    for skill in skills_list:
        if skill in text:
            detected_skills.append(skill)

    return list(set(detected_skills))