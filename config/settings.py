import os


def load_settings():
    settings = {}
    settings["storage_backend"] = os.getenv("STORAGE_BACKEND", "local")
    settings["local_data_dir"] = os.getenv("LOCAL_DATA_DIR", "data")
    settings["s3_bucket"] = os.getenv("S3_BUCKET", "")
    settings["s3_region"] = os.getenv("AWS_REGION", "us-east-1")
    settings["remotive_api_url"] = os.getenv(
        "REMOTIVE_API_URL", "https://remotive.com/api/remote-jobs"
    )
    settings["request_timeout_seconds"] = int(os.getenv("REQUEST_TIMEOUT_SECONDS", "15"))
    settings["max_retries"] = int(os.getenv("MAX_RETRIES", "3"))
    return settings