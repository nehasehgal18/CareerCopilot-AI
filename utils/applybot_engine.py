import requests
import pandas as pd
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity


model = SentenceTransformer(
    "all-MiniLM-L6-v2"
)


def fetch_and_rank_jobs(
    resume_text,
    extracted_skills
):

    url = "https://remoteok.com/api"

    jobs_data = requests.get(
        url,
        headers={
            "User-Agent": "Mozilla"
        }
    ).json()

    jobs = []

    for job in jobs_data[1:]:

        jobs.append({

            "company":
            job.get("company", ""),

            "title":
            job.get("position", ""),

            "location":
            job.get(
                "location",
                "Remote"
            ),

            "link":
            job.get("url", ""),

            "description":
            job.get(
                "position",
                ""
            )
            + " "
            + " ".join(
                job.get(
                    "tags",
                    []
                )
            )
        })

    resume_emb = model.encode(
        resume_text
    ).reshape(1, -1)

    job_texts = [
        j["description"]
        for j in jobs
    ]

    job_emb = model.encode(
        job_texts
    )

    scores = cosine_similarity(
        resume_emb,
        job_emb
    )[0]

    ranked_jobs = []

    for i, job in enumerate(jobs):

        if scores[i] >= 0.30:

            email = f"""
Subject: Application for {job['title']}

Dear Hiring Team,

I am interested in applying for the role of {job['title']} at {job['company']}.

My skills include:
{", ".join(extracted_skills)}

I would love to contribute to your organization.

Regards,
Neha Sehgal
"""

            ranked_jobs.append({

                "Company":
                job["company"],

                "Role":
                job["title"],

                "Location":
                job["location"],

                "Match Score":
                round(
                    float(scores[i]) * 100,
                    2
                ),

                "Apply Link":
                job["link"],

                "HR Email":
                email
            })

    ranked_jobs = sorted(
        ranked_jobs,
        key=lambda x:
        x["Match Score"],
        reverse=True
    )

    return pd.DataFrame(
        ranked_jobs[:10]
    )