
import os
import requests
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("GITHUB_TOKEN")
username = os.getenv("GITHUB_USERNAME")
repo = os.getenv("GITHUB_REPO")

headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/vnd.github+json"
}

# Verify GitHub account
response = requests.get(
    "https://api.github.com/user",
    headers=headers,
    timeout=15
)

print("GitHub authentication status:", response.status_code)

if response.status_code == 200:
    print("Authenticated user:", response.json()["login"])
else:
    print("Authentication failed:", response.text)
    exit(1)

# Verify repository access
repo_response = requests.get(
    f"https://api.github.com/repos/{username}/{repo}",
    headers=headers,
    timeout=15
)

print("Repository access status:", repo_response.status_code)

if repo_response.status_code == 200:
    print("Repository:", repo_response.json()["full_name"])
    print("GitHub integration ready!")
else:
    print("Repository access failed:", repo_response.text)

