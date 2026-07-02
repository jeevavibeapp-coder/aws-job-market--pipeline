import sys

sys.path.insert(0, ".")

from src.ingestion.ingest_raw import build_partition_key, validate_jobs


def test_validate_jobs_returns_true_when_jobs_exist():
    jobs = [{"title": "Data Engineer"}, {"title": "Cloud Engineer"}]
    result = validate_jobs(jobs, "data engineer")
    assert result == True


def test_validate_jobs_returns_false_when_empty():
    jobs = []
    result = validate_jobs(jobs, "data engineer")
    assert result == False


def test_build_partition_key_contains_search_term():
    key = build_partition_key("remotive", "data engineer")
    assert "data_engineer" in key


def test_build_partition_key_replaces_spaces_with_underscore():
    key = build_partition_key("remotive", "cloud engineer")
    assert "cloud engineer" not in key
    assert "cloud_engineer" in key


def test_build_partition_key_has_correct_source():
    key = build_partition_key("remotive", "data analyst")
    assert key.startswith("raw/remotive/")