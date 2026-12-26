import sqlite3
from config import BASE_DIR

DB_PATH = BASE_DIR / "jobs.db"


def create_database():
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            job_title TEXT,
            company_name TEXT,
            country TEXT,
            job_location TEXT,
            job_url TEXT UNIQUE,
            source TEXT,
            salary TEXT,
            visa_sponsorship TEXT,
            date_posted TEXT,
            date_found TEXT
        )
    """)

    connection.commit()
    connection.close()


def save_job(job):
    connection = sqlite3.connect(DB_PATH)
    cursor = connection.cursor()

    try:
        cursor.execute("""
            INSERT OR IGNORE INTO jobs (
                job_title, company_name, country,
                job_location, job_url, source,
                salary, visa_sponsorship,
                date_posted, date_found
            )
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        """, (
            job.get("job_title"),
            job.get("company_name"),
            job.get("country"),
            job.get("job_location"),
            job.get("job_url"),
            job.get("source"),
            job.get("salary"),
            job.get("visa_sponsorship"),
            job.get("date_posted"),
            job.get("date_found")
        ))

        connection.commit()
        return cursor.rowcount == 1

    finally:
        connection.close()


if __name__ == "__main__":
    create_database()

    sample_job = {
        "job_title": "SQL Server DBA",
        "company_name": "Test Company",
        "country": "India",
        "job_location": "Hyderabad",
        "job_url": "https://example.com/test-dba-job",
        "source": "Test",
        "salary": "25 LPA",
        "visa_sponsorship": "Not Required",
        "date_posted": "2026-12-26",
        "date_found": "2026-12-26"
    }

    first_save = save_job(sample_job)
    second_save = save_job(sample_job)

    print("First save:", first_save)
    print("Second save:", second_save)