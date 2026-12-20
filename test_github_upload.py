
from backend.github_service import upload_file
import requests

code = """
#include <iostream>
using namespace std;

int main() {
    cout << "Hello from CodeSync!" << endl;
    return 0;
}
"""

try:
    result = upload_file(
        file_path="solutions/test_upload.cpp",
        content=code,
        commit_message="CodeSync: Add first C++ solution"
    )

    print("Upload successful!")
    print("Commit:", result["commit"]["message"])
    print("File URL:", result["content"]["html_url"])

except requests.exceptions.HTTPError as error:
    print("Upload failed!")
    print("HTTP status:", error.response.status_code)
    print("GitHub error:", error.response.text)
    print("Request ID:", error.response.headers.get("X-GitHub-Request-Id"))
    print("SSO header:", error.response.headers.get("X-GitHub-SSO"))
