import sys
from datetime import datetime, timezone

sys.path.insert(0, ".")

from config.settings import load_settings
from src.ingestion.remotive_client import fetch_jobs
from src.storage.storage_backend import save_data


def build_partition_key(source):
    now = datetime.now(timezone.utc)
    year = now.strftime("%Y")
    month = now.strftime("%m")
    day = now.strftime("%d")
    time_part = now.strftime("%H%M%S")
    key = "raw/" + source + "/year=" + year + "/month=" + month + "/day=" + day + "/jobs_" + time_part + ".json"
    return key


def run_ingestion(search_term):
    settings = load_settings()

    raw_response = fetch_jobs(
        settings["remotive_api_url"],
        search_term,
        settings["request_timeout_seconds"],
        settings["max_retries"],
    )

    jobs_list = raw_response.get("jobs", [])

    payload = {}
    payload["ingested_at_utc"] = datetime.now(timezone.utc).isoformat()
    payload["source"] = "remotive"
    payload["search_term"] = search_term
    payload["job_count"] = len(jobs_list)
    payload["jobs"] = jobs_list

    key = build_partition_key("remotive")
    saved_path = save_data(payload, settings, key)

    print("Ingested " + str(payload["job_count"]) + " jobs -> " + saved_path)
    return saved_path


if __name__ == "__main__":
    run_ingestion("data engineer")