import json
import os
import boto3


def save_to_local(data, base_dir, key):
    full_path = os.path.join(base_dir, key)
    folder = os.path.dirname(full_path)
    os.makedirs(folder, exist_ok=True)
    with open(full_path, "w") as f:
        json.dump(data, f, indent=2)
    return full_path


def save_to_s3(data, bucket, region, key):
    client = boto3.client("s3", region_name=region)
    body = json.dumps(data, indent=2).encode("utf-8")
    client.put_object(Bucket=bucket, Key=key, Body=body)
    return f"s3://{bucket}/{key}"


def save_data(data, settings, key):
    if settings["storage_backend"] == "s3":
        return save_to_s3(data, settings["s3_bucket"], settings["s3_region"], key)
    else:
        return save_to_local(data, settings["local_data_dir"], key)