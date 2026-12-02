# Steps:
# Set Up a GitHub Sandbox   
# - Create a new repository in your personal GitHub account.
# - Use Git commands for creating branches and making commits
# Make Repository Changes       
# Create a feature branch and make some changes.
# Merge changes into the master branch using a pull request.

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

dotenv.load_dotenv()

GH_TOKEN = os.getenv("GH_TOKEN")

headers = {
    'Authorization': f'Bearer {GH_TOKEN}'
}