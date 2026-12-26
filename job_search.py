
from countries import ALL_COUNTRIES
from job_roles import JOB_ROLES as SEARCH_ROLES, SECONDARY_ROLES
from profile import CANDIDATE_PROFILE
from job_sources import JOB_SOURCES


def display_search_configuration():
    print("=" * 60)
    print("INTERNATIONAL DBA & AZURE JOB SEARCH")
    print("=" * 60)

    print("\nCandidate Experience:")
    print(CANDIDATE_PROFILE["total_experience"])

    print("\nCurrent Location:")
    print(CANDIDATE_PROFILE["work_preferences"]["current_location"])

    print("\nVisa Sponsorship Required:")
    print(CANDIDATE_PROFILE["work_preferences"]["visa_sponsorship_required"])

    print("\nRelocation Ready:")
    print(CANDIDATE_PROFILE["work_preferences"]["willing_to_relocate"])

    print("\nIndia Minimum Salary:")
    print(CANDIDATE_PROFILE["salary_preferences"]["India"]["minimum_target"])

    print("\nSQL Server DBA Experience:")
    print(CANDIDATE_PROFILE["experience"]["sql_server_dba"])

    print("\nAzure Cloud Experience:")
    print(CANDIDATE_PROFILE["experience"]["azure_cloud_administration"])

    print("\nAWS RDS Experience:")
    print(CANDIDATE_PROFILE["experience"]["aws_rds_dba"])

    print("\nTotal Countries:")
    print(len(ALL_COUNTRIES))

    print("\nPrimary Job Roles:")
    for role in SEARCH_ROLES:
        print("-", role)

    print("\nSecondary Job Roles:")
    for role in SECONDARY_ROLES:
        print("-", role)

    print("\nEnabled Job Sources:")
    for source, details in JOB_SOURCES.items():
        if details["enabled"]:
            print("-", source)


def generate_search_queries():
    queries = []

    for country in ALL_COUNTRIES:
        for role in SEARCH_ROLES:
            query = f"{role} jobs in {country}"
            queries.append(query)

    return queries


def display_search_queries():
    queries = generate_search_queries()

    print("\n" + "=" * 60)
    print("JOB SEARCH QUERY GENERATOR")
    print("=" * 60)

    print("\nTotal Search Queries:", len(queries))

    print("\nFirst 10 Search Queries:")

    for query in queries[:10]:
        print("-", query)


if __name__ == "__main__":
    display_search_configuration()
    display_search_queries()
