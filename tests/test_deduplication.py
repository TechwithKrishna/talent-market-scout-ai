
from schemas import JobResult
from tools import deduplicate_jobs


def test_remove_duplicate_jobs():
    """Check whether identical listings are removed."""

    jobs = [
        JobResult(
            job_title="Data Scientist",
            company="Company A",
            location="Delhi",
        ),
        JobResult(
            job_title="Data Scientist",
            company="Company A",
            location="Delhi",
        ),
        JobResult(
            job_title="Data Analyst",
            company="Company B",
            location="Noida",
        ),
    ]

    result = deduplicate_jobs(jobs)

    assert len(result) == 2


def test_keep_unique_jobs():
    """Check whether different listings are preserved."""

    jobs = [
        JobResult(
            job_title="Data Scientist",
            company="Company A",
            location="Delhi",
        ),
        JobResult(
            job_title="Data Analyst",
            company="Company B",
            location="Delhi",
        ),
    ]

    result = deduplicate_jobs(jobs)

    assert len(result) == 2


def test_case_insensitive_duplicates():
    """Check whether capitalization differences are ignored."""

    jobs = [
        JobResult(
            job_title="Data Scientist",
            company="Company A",
            location="Delhi",
        ),
        JobResult(
            job_title="data scientist",
            company="company a",
            location="delhi",
        ),
    ]

    result = deduplicate_jobs(jobs)

    assert len(result) == 1


def test_empty_job_list():
    """Check behavior with no job listings."""

    result = deduplicate_jobs([])

    assert result == []
