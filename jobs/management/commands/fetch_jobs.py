from django.core.management.base import BaseCommand
from django.utils.dateparse import parse_datetime
import requests

from jobs.classify import classify_title
from jobs.greenhouse import fetch_jobs
from jobs.models import Company, Job


class Command(BaseCommand):
    help = "Fetch jobs from Greenhouse and save them to the database."

    def add_arguments(self, parser):
        parser.add_argument("--limit", type=int, default=None)

    def handle(self, *args, **options):
        companies = Company.objects.filter(active=True, ats="greenhouse")

        for company in companies:
            try:
                fetched = fetch_jobs(company.board_slug)
            except requests.RequestException as error:
                self.stderr.write(f"Could not fetch {company.name}: {error}")
                continue

            if options["limit"]:
                fetched = fetched[: options["limit"]]

            new_count = 0
            for item in fetched:
                posted_at = parse_datetime(item["posted_at"]) if item.get("posted_at") else None
                job, created = Job.objects.update_or_create(
                    company=company,
                    external_id=item["external_id"],
                    defaults={
                        "title": item["title"],
                        "location": item["location"],
                        "remote": item["remote"],
                        "url": item["url"],
                        "description": item["description"],
                        "posted_at": posted_at,
                        "category": classify_title(item["title"]),
                        "is_active": True,
                    },
                )
                if created:
                    new_count += 1

            self.stdout.write(f"{company.name}: {len(fetched)} jobs, {new_count} new")

