from django.core.paginator import Paginator
from django.db.models import F, Q
from django.shortcuts import render

from .models import Company, Job


def newest_first(queryset):
    # Jobs without a date go last
    return queryset.order_by(F("posted_at").desc(nulls_last=True), "-id")


def home(request):
    active = Job.objects.filter(is_active=True)
    context = {
        "total_jobs": active.count(),
        "total_companies": Company.objects.filter(active=True).count(),
        "finance_count": active.filter(category="finance").count(),
        "it_count": active.filter(category="it").count(),
        "latest_jobs": newest_first(active.select_related("company"))[:6],
    }
    return render(request, "jobs/home.html", context)


def job_list(request):
    q = request.GET.get("q", "").strip()
    location = request.GET.get("location", "").strip()
    category = request.GET.get("category", "")
    remote = request.GET.get("remote") == "on"

    jobs = Job.objects.filter(is_active=True).select_related("company")
    if q:
        jobs = jobs.filter(Q(title__icontains=q) | Q(company__name__icontains=q))
    if location:
        jobs = jobs.filter(location__icontains=location)
    if category in ("finance", "it"):
        jobs = jobs.filter(category=category)
    if remote:
        jobs = jobs.filter(remote=True)

    page = Paginator(newest_first(jobs), 12).get_page(request.GET.get("page"))

    # The current filters without "page", for the pagination links
    params = request.GET.copy()
    params.pop("page", None)

    context = {
        "page": page,
        "q": q,
        "location": location,
        "category": category,
        "remote": remote,
        "qs": params.urlencode(),
    }

    # HTMX asks for just the results; a normal visit gets the full page
    is_htmx = request.headers.get("HX-Request") and not request.headers.get(
        "HX-History-Restore-Request"
    )
    template = "jobs/_job_results.html" if is_htmx else "jobs/job_list.html"
    return render(request, template, context)