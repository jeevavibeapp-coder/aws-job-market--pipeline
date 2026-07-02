import time
import requests


def fetch_jobs(api_url, search_term, timeout_seconds, max_retries):
    params = {"search": search_term}

    attempt = 1
    while attempt <= max_retries:
        try:
            response = requests.get(api_url, params=params, timeout=timeout_seconds)
            response.raise_for_status()
            return response.json()
        except requests.RequestException as error:
            print(f"Attempt {attempt} failed: {error}")
            wait_time = attempt * 2
            time.sleep(wait_time)
            attempt = attempt + 1

    raise RuntimeError("Remotive API failed after " + str(max_retries) + " attempts")