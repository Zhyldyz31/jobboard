import requests

URL = "https://boards-api.greenhouse.io/v1/boards/{slug}/jobs"


def fetch_jobs(slug, with_content=False):
    params = {"content": "true"} if with_content else {}
    response = requests.get(URL.format(slug=slug), params=params, timeout=20)
    response.raise_for_status()
    data = response.json()
    jobs = []
    for item in data["jobs"]:
        location = (item.get("location") or {}).get("name", "")
        jobs.append(
            {
                "external_id": str(item["id"]),
                "title": item["title"],
                "location": location,
                "remote": "remote" in location.lower(),
                "url": item["absolute_url"],
                "description": item.get("content", ""),
                "posted_at": item.get("first_published") or item.get("updated_at")
            }
        )
    return jobs