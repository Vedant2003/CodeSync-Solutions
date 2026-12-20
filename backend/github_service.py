
import os
import base64
import requests
from dotenv import load_dotenv

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
GITHUB_USERNAME = os.getenv("GITHUB_USERNAME")
GITHUB_REPO = os.getenv("GITHUB_REPO")

GITHUB_API_URL = "https://api.github.com"


def upload_file(file_path: str, content: str, commit_message: str):
    """
    Uploads a file to the configured GitHub repository.
    """

    if not GITHUB_TOKEN or not GITHUB_USERNAME or not GITHUB_REPO:
        raise ValueError("GitHub configuration is missing in .env")

    url = (
        f"{GITHUB_API_URL}/repos/"
        f"{GITHUB_USERNAME}/{GITHUB_REPO}/contents/{file_path}"
    )

    headers = {
        "Authorization": f"Bearer {GITHUB_TOKEN}",
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28"
    }

    # Check whether the file already exists.
    existing_file = requests.get(url, headers=headers, timeout=15)

    payload = {
        "message": commit_message,
        "content": base64.b64encode(
            content.encode("utf-8")
        ).decode("utf-8")
    }

    if existing_file.status_code == 200:
        payload["sha"] = existing_file.json()["sha"]
    elif existing_file.status_code != 404:
        existing_file.raise_for_status()

    response = requests.put(
        url,
        headers=headers,
        json=payload,
        timeout=15
    )

    response.raise_for_status()

    return response.json()
