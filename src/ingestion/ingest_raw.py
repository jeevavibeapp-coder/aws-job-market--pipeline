import sys
from datetime import datetime, timezone

sys.path.insert(0, ".")

from config.settings import load_settings
from src.ingestion.remotive_client import fetch_jobs
from src.storage.storage_backend import save_data


def build_partition_key(source, search_term):
    now = datetime.now(timezone.utc)
    year = now.strftime("%Y")
    month = now.strftime("%m")
    day = now.strftime("%d")
    time_part = now.strftime("%H%M%S%f")
    safe_term = search_term.replace(" ", "_")
    key = "raw/" + source + "/year=" + year + "/month=" + month + "/day=" + day + "/jobs_" + safe_term + "_" + time_part + ".json"
    return key

def validate_jobs(jobs_list, search_term):
    if len(jobs_list) == 0:
        print("WARNING: 0 jobs returned for search term '" + search_term + "'. Skipping save.")
        return False
    return True

def run_ingestion(search_term):
    settings = load_settings()

    raw_response = fetch_jobs(
        settings["remotive_api_url"],
        search_term,
        settings["request_timeout_seconds"],
        settings["max_retries"],
    )

    jobs_list = raw_response.get("jobs", [])

    if not validate_jobs(jobs_list, search_term):
        return None

    payload = {}
    payload["ingested_at_utc"] = datetime.now(timezone.utc).isoformat()
    payload["source"] = "remotive"
    payload["search_term"] = search_term
    payload["job_count"] = len(jobs_list)
    payload["jobs"] = jobs_list

    key = build_partition_key("remotive", search_term)
    saved_path = save_data(payload, settings, key)

    print("Ingested " + str(payload["job_count"]) + " jobs (" + search_term + ") -> " + saved_path)
    return saved_path


def run_multiple_searches(search_terms):
    saved_files = []
    for term in search_terms:
        result = run_ingestion(term)
        if result is not None:
            saved_files.append(result)
    print("Completed: " + str(len(saved_files)) + " out of " + str(len(search_terms)) + " searches saved successfully.")
    return saved_files


if __name__ == "__main__":
    search_terms = ["data engineer", "cloud engineer", "data analyst"]
    run_multiple_searches(search_terms)