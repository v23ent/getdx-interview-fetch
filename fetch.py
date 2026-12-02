# Steps:
# Set Up a GitHub Sandbox   
# - Create a new repository in your personal GitHub account.
# - Use Git commands for creating branches and making commits
# - Make Repository Changes       
# - Create a feature branch and make some changes.
# - Merge changes into the master branch using a pull request.

# Create a Ruby Script
# Write a script that fetches merged pull request data from the GitHub API.
# Output the results to a CSV file.
#  
# CSV Output Requirements:
# Author information (GitHub user details)
# Merger information (same as author for this exercise)
# Pull request details:       
# Number of additions
# Number of deletions
# PR creation timestamp
# PR merge timestamp
# Time difference between creation and merge


# Deliverables
# Submit:
# The SQL Query
# The Ruby/Rails script used for data extraction.
# The generated CSV file containing the required fields.


import os
import dotenv
import requests
import traceback
import csv
from datetime import datetime

dotenv.load_dotenv()

GH_TOKEN = os.getenv("GH_TOKEN")
GH_PR_URL = 'https://api.github.com/repos/v23ent/getdx-interview-fetch/pulls'

headers = {
    'Authorization': f'Bearer {GH_TOKEN}',
    'Accept': 'application/vnd.github+json'
}
params = {
    'state': 'all',
    'per_page': 100
}


def parse_ts(ts):
    return datetime.fromisoformat(ts.replace('Z', '+00:00'))
try:
    response = requests.get(
        url=GH_PR_URL,
        headers=headers,
        params=params
    )
    response.raise_for_status()

    if response.status_code == 200:
        prs = response.json()
        with open('prs.csv', 'w', newline='') as csvfile:
            prwriter = csv.writer(
                csvfile,
                delimiter=',',
                quotechar='|',
                quoting=csv.QUOTE_MINIMAL
            )
            prwriter.writerow(['author', 'merger', 'pr_details', 'additions', 'deletions', 'created_at', 'merged_at', 'lead_time'])
            for pr in prs:
                # Only merged PRs are of interest
                if not pr.get('merged_at'):
                    continue

                # The list endpoint omits additions/deletions/merged_by,
                # so fetch the single PR for full details
                detail_response = requests.get(url=pr['url'], headers=headers)
                detail_response.raise_for_status()
                detail = detail_response.json()

                created_at = parse_ts(detail['created_at'])
                merged_at = parse_ts(detail['merged_at'])
                merged_by = detail.get('merged_by') or {}

                prwriter.writerow([
                    detail['user']['login'],
                    merged_by.get('login', ''),
                    f"#{detail['number']} {detail['title']}",
                    detail['additions'],
                    detail['deletions'],
                    detail['created_at'],
                    detail['merged_at'],
                    merged_at - created_at,
                ])

    else:
        print(f'ERROR: status code = {response.status_code}')
except Exception as e:
    print(e)
    traceback.print_exc()
