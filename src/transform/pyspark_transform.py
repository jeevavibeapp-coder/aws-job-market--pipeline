import sys

sys.path.insert(0, ".")

import glob
from pyspark.sql import SparkSession
from pyspark.sql.functions import col, explode
from src.transform.data_quality import run_all_checks

def get_spark_session():
    spark = SparkSession.builder.appName("job_market_transform").getOrCreate()
    spark.sparkContext.setLogLevel("WARN")
    return spark


def find_raw_files(base_path):
    pattern = base_path + "/**/*.json"
    files = glob.glob(pattern, recursive=True)
    return files


def transform_jobs(spark, raw_file_paths):
    raw_df = spark.read.option("multiLine", True).json(raw_file_paths)

    jobs_exploded = raw_df.select(
        col("source"),
        col("search_term"),
        col("ingested_at_utc"),
        explode(col("jobs")).alias("job")
    )

    curated_df = jobs_exploded.select(
        col("job.id").alias("job_id"),
        col("job.title").alias("title"),
        col("job.company_name").alias("company_name"),
        col("job.category").alias("category"),
        col("job.job_type").alias("job_type"),
        col("job.candidate_required_location").alias("location"),
        col("job.salary").alias("salary"),
        col("job.publication_date").alias("publication_date"),
        col("search_term"),
        col("ingested_at_utc"),
    )

    deduplicated_df = curated_df.orderBy(col("ingested_at_utc").desc()).dropDuplicates(["job_id"])

    return deduplicated_df


if __name__ == "__main__":
    spark = get_spark_session()

    raw_files = find_raw_files("data/raw/remotive")
    print("Found " + str(len(raw_files)) + " raw files to process")

    curated_df = transform_jobs(spark, raw_files)

    print("Curated row count: " + str(curated_df.count()))
    curated_df.show(10, truncate=False)

    quality_passed = run_all_checks(curated_df)

    if quality_passed:
        curated_df.write.mode("overwrite").parquet("data/curated/jobs")
        print("Saved curated data to data/curated/jobs")
    else:
        print("Save skipped due to data quality failures")

    spark.stop()