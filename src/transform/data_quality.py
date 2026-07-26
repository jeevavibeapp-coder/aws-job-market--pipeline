def check_row_count(df, step_name):
    count = df.count()
    if count == 0:
        print("FAILED [" + step_name + "]: row count is 0")
        return False
    print("PASSED [" + step_name + "]: " + str(count) + " rows")
    return True


def check_no_nulls(df, column_name, step_name):
    null_count = df.filter(df[column_name].isNull()).count()
    if null_count > 0:
        print("FAILED [" + step_name + "]: " + str(null_count) + " nulls found in " + column_name)
        return False
    print("PASSED [" + step_name + "]: no nulls in " + column_name)
    return True


def check_no_duplicates(df, column_name, step_name):
    total_count = df.count()
    distinct_count = df.select(column_name).distinct().count()
    if total_count != distinct_count:
        duplicate_count = total_count - distinct_count
        print("FAILED [" + step_name + "]: " + str(duplicate_count) + " duplicate " + column_name + " values found")
        return False
    print("PASSED [" + step_name + "]: no duplicates in " + column_name)
    return True


def run_all_checks(df):
    results = []
    results.append(check_row_count(df, "row_count_check"))
    results.append(check_no_nulls(df, "job_id", "job_id_null_check"))
    results.append(check_no_nulls(df, "title", "title_null_check"))
    results.append(check_no_duplicates(df, "job_id", "job_id_duplicate_check"))

    all_passed = all(results)
    if all_passed:
        print("ALL DATA QUALITY CHECKS PASSED")
    else:
        print("SOME DATA QUALITY CHECKS FAILED")
    return all_passed