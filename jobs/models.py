from datetime import timedelta
from django.db import models
from django.utils import timezone


class Company(models.Model):
    name = models.CharField(max_length=200)
    ats = models.CharField(max_length=20)
    board_slug = models.CharField(max_length=200)
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class Job(models.Model):
    class Category(models.TextChoices):
        FINANCE = "finance", "Finance"
        IT = "it", "IT"
        OTHER = "other", "Other"

    company = models.ForeignKey(Company, on_delete=models.CASCADE, related_name="jobs")
    external_id = models.CharField(max_length=200)
    title = models.CharField(max_length=300)
    location = models.CharField(max_length=300, blank=True)
    remote = models.BooleanField(default=False)
    description = models.TextField(blank=True)
    url = models.URLField(max_length=1000)
    posted_at = models.DateTimeField(null=True, blank=True)
    category = models.CharField(
        max_length=10, choices=Category.choices, default=Category.OTHER
    )
    is_active = models.BooleanField(default=True)

    class Meta:
        constraints = [
            models.UniqueConstraint(
                fields=["company", "external_id"], name="unique_job_per_company"
            )
        ]

    def __str__(self):
        return f"{self.title} @ {self.company.name}"

    @property
    def is_new(self):
        return bool(self.posted_at) and self.posted_at >= timezone.now() - timedelta(days=3)