python manage.py makemigrations jobs
python manage.py migrate


from jobs.greenhouse import fetch_jobs

jobs = fetch_jobs("stripe")[:10]

print(len(jobs))

print(jobs[0]["title"], jobs[0]["location"])