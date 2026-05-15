import requests


def fetch_live_jobs():

    url = "https://remoteok.com/api"

    headers = {
        "User-Agent": "Mozilla/5.0"
    }

    response = requests.get(
        url,
        headers=headers
    )

    jobs_data = response.json()

    return jobs_data[1:]