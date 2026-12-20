import os
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("GITHUB_TOKEN")

print("Token configured:", bool(token))
print("Username:", os.getenv("GITHUB_USERNAME"))
print("Repository:", os.getenv("GITHUB_REPO"))