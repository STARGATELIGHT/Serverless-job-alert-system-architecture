import json
import feedparser
import requests
import boto3
from datetime import datetime

# ================= CONFIG =================
KEYWORDS = "AWS DevOps Engineer"
EMAIL_SENDER = "gweh.david@yahoo.com"
EMAIL_RECEIVER = "gweh.david@yahoo.com"
MAX_JOBS = 30
REGION = "us-east-1"
# ==========================================

ses = boto3.client("ses", region_name=REGION)

# ----------- Helper -----------------------

def normalize_job(title, link, source):
    return {
        "title": title.strip(),
        "link": link.strip(),
        "source": source
    }

# ----------- RSS Fetcher ------------------

def fetch_rss(source_name, url):
    jobs = []
    try:
        feed = feedparser.parse(url)
        for entry in feed.entries[:10]:
            jobs.append(
                normalize_job(entry.title, entry.link, source_name)
            )
    except Exception as e:
        print(f"{source_name} failed: {e}")
    return jobs

# ----------- API Fetchers -----------------

def fetch_remoteok():
    jobs = []
    try:
        response = requests.get("https://remoteok.com/api")
        data = response.json()
        for job in data[1:15]:
            if KEYWORDS.lower() in job.get("position", "").lower():
                jobs.append(
                    normalize_job(
                        job["position"],
                        job["url"],
                        "RemoteOK"
                    )
                )
    except Exception as e:
        print(f"RemoteOK failed: {e}")
    return jobs

def fetch_usajobs():
    jobs = []
    try:
        headers = {"User-Agent": "job-alert-system"}
        url = f"https://data.usajobs.gov/api/search?Keyword={KEYWORDS}"
        response = requests.get(url, headers=headers)
        results = response.json()
        for item in results.get("SearchResult", {}).get("SearchResultItems", [])[:10]:
            title = item["MatchedObjectDescriptor"]["PositionTitle"]
            link = item["MatchedObjectDescriptor"]["PositionURI"]
            jobs.append(normalize_job(title, link, "USAJobs"))
    except Exception as e:
        print(f"USAJobs failed: {e}")
    return jobs

# ----------- Aggregate --------------------

def fetch_all_jobs():
    all_jobs = []

    # RSS sources
    rss_sources = {
        "Indeed": f"https://www.indeed.com/rss?q=AWS+DevOps+Engineer",
        "ZipRecruiter": f"https://www.ziprecruiter.com/jobs-search?search=AWS+DevOps+Engineer&format=rss",
        "WeWorkRemotely": "https://weworkremotely.com/categories/remote-programming-jobs.rss"
    }

    for name, url in rss_sources.items():
        all_jobs.extend(fetch_rss(name, url))

    # API sources
    all_jobs.extend(fetch_remoteok())
    all_jobs.extend(fetch_usajobs())

    # Deduplicate by link
    unique_jobs = {job["link"]: job for job in all_jobs}

    return list(unique_jobs.values())[:MAX_JOBS]

# ----------- Email Sender -----------------

def send_email(jobs):
    if not jobs:
        body = "No new AWS DevOps jobs found today."
    else:
        body = "\n\n".join([
            f"[{job['source']}]\n{job['title']}\n{job['link']}"
            for job in jobs
        ])

    ses.send_email(
        Source=EMAIL_SENDER,
        Destination={"ToAddresses": [EMAIL_RECEIVER]},
        Message={
            "Subject": {
                "Data": f"AWS DevOps Jobs - {datetime.utcnow().date()}"
            },
            "Body": {
                "Text": {"Data": body}
            }
        }
    )

# ----------- Lambda Handler ---------------

def lambda_handler(event, context):
    jobs = fetch_all_jobs()
    send_email(jobs)
    return {
        "statusCode": 200,
        "body": f"Sent {len(jobs)} jobs successfully."
    }