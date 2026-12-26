
import os
import requests
from dotenv import load_dotenv

load_dotenv()

APP_ID = os.getenv("ADZUNA_APP_ID")
APP_KEY = os.getenv("ADZUNA_APP_KEY")

BASE_URL = "https://api.adzuna.com/v1/api"


def test_adzuna_connection():

    if not APP_ID or not APP_KEY:
        print("ERROR: Adzuna credentials not found in .env")
        return

    country = "in"

    url = f"{BASE_URL}/jobs/{country}/search/1"

    params = {
        "app_id": APP_ID,
        "app_key": APP_KEY,
        "what": "SQL Server DBA",
        "results_per_page": 5,
        "content-type": "application/json"
    }

    try:
        print("Connecting to Adzuna API...")

        response = requests.get(
            url,
            params=params,
            timeout=30
        )

        if response.status_code == 200:
            data = response.json()

            print("\nAdzuna API connection successful!")
            print("Total matching jobs:", data.get("count", 0))

            for job in data.get("results", []):
                company = job.get("company") or {}
                location = job.get("location") or {}

                print("\nJob Title:", job.get("title"))
                print("Company:", company.get("display_name"))
                print("Location:", location.get("display_name"))
                print("Job URL:", job.get("redirect_url"))

        else:
            print("API request failed.")
            print("Status Code:", response.status_code)
            print("Response:", response.text[:500])

    except requests.exceptions.RequestException as error:
        print("Connection error:", error)


if __name__ == "__main__":
    test_adzuna_connection()
