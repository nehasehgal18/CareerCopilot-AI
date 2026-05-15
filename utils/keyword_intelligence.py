import requests
import pandas as pd
import re


skills_db = [

    "Python","SQL","Power BI","Tableau","Excel",
    "Machine Learning","Deep Learning","AWS",
    "Azure","GCP","Snowflake","ETL","Airflow",
    "Spark","Hadoop","TensorFlow","PyTorch",
    "NLP","Generative AI","Data Engineering",
    "Data Analysis","Statistics","Java","C++",
    "Docker","Kubernetes","Linux","Git",
    "MongoDB","PostgreSQL"
]


def analyze_job_market(job_role):

    url = "https://remoteok.com/api"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(
        url,
        headers=headers
    )

    jobs_data = response.json()

    matched_jobs = []

    search_keywords = job_role.lower().split()

    for job in jobs_data[1:]:

        title = str(
            job.get("position", "")
        ).lower()

        description = str(
            job.get("description", "")
        ).lower()

        combined_text = (
            title + " " + description
        )

        if any(
            keyword in combined_text
            for keyword in search_keywords
        ):

            matched_jobs.append({

                "title":
                job.get("position", ""),

                "company":
                job.get("company", ""),

                "description":
                job.get("description", "")
            })

    if len(matched_jobs) == 0:

        return None, 0

    all_descriptions = ""

    for job in matched_jobs:

        all_descriptions += (
            job["description"] + " "
        )

    all_descriptions = (
        all_descriptions.lower()
    )

    all_descriptions = re.sub(
        r"<.*?>",
        " ",
        all_descriptions
    )

    all_descriptions = re.sub(
        r"[^a-zA-Z0-9+# ]",
        " ",
        all_descriptions
    )

    skill_counts = {}

    for skill in skills_db:

        count = all_descriptions.count(
            skill.lower()
        )

        if count > 0:

            skill_counts[skill] = count

    sorted_skills = sorted(
        skill_counts.items(),
        key=lambda x: x[1],
        reverse=True
    )

    df = pd.DataFrame(
        sorted_skills,
        columns=["Skill", "Frequency"]
    )

    return df, len(matched_jobs)