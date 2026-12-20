# CodeSync 🚀

**Automatically sync your accepted LeetCode solutions to GitHub.**

CodeSync is a Python-based automation project that detects accepted LeetCode submissions through a Chrome browser extension and automatically uploads the submitted source code to a GitHub repository.

Instead of manually copying and committing solutions, CodeSync automates the entire workflow.

## ✨ Features

- Automatically detects accepted LeetCode submissions.
- Extracts submitted source code from the submission details page.
- Supports C++, Python, and Java.
- Uses a Chrome Manifest V3 browser extension.
- Provides a FastAPI backend for processing submissions.
- Uploads solutions directly to GitHub using the GitHub REST API.
- Organizes solutions by platform and problem name.
- Avoids repeated uploads within the same browser tab after a successful upload.

## 🏗️ Architecture

```text
       LeetCode
          |
          | Accepted Submission
          v
   Chrome Extension
          |
          | Extract Problem & Code
          v
   Background Service Worker
          |
          | HTTP POST Request
          v
      FastAPI Backend
          |
          | Validate Submission
          v
     GitHub Service
          |
          | GitHub REST API
          v
    GitHub Repository
          |
          v
   solutions/leetcode/
```

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API |
| Pydantic | Request validation |
| Chrome Extension (Manifest V3) | Submission detection |
| JavaScript | Browser automation |
| GitHub REST API | Uploading solutions |
| Requests | HTTP communication |
| python-dotenv | Environment configuration |

## 📁 Project Structure

```text
CodeSync/
│
├── backend/
│   ├── main.py
│   ├── github_service.py
│   └── requirements.txt
│
├── extension/
│   ├── manifest.json
│   ├── content.js
│   └── background.js
│
├── solutions/
│   └── leetcode/
│
├── tests/
│
├── .env.example
├── .gitignore
└── README.md
```

## ⚙️ Prerequisites

Before running CodeSync, install:

- Python 3.12+
- Google Chrome
- Git
- A GitHub account
- A GitHub Personal Access Token (fine-grained)

The GitHub token needs access to the target repository with **Contents: Read and write** permission. Metadata read access is also required.

## 🚀 Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Vedant2003/CodeSync-Solutions.git
cd CodeSync-Solutions
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it in Git Bash:

```bash
source venv/Scripts/activate
```

### 3. Install dependencies

```bash
pip install -r backend/requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root using `.env.example` as a template.

```env
GITHUB_TOKEN=your_github_personal_access_token
GITHUB_USERNAME=your_github_username
GITHUB_REPO=your_repository_name
```

**Security:** Never commit your `.env` file or expose your GitHub Personal Access Token.

### 5. Start the FastAPI backend

From the project root, run:

```bash
uvicorn backend.main:app --reload
```

The backend will be available at:

```text
http://127.0.0.1:8000
```

Interactive API documentation:

```text
http://127.0.0.1:8000/docs
```

### 6. Install the Chrome extension

1. Open Google Chrome.
2. Navigate to `chrome://extensions`.
3. Enable **Developer mode**.
4. Click **Load unpacked**.
5. Select the project's `extension` folder.
6. Ensure the CodeSync extension is enabled.

## 💻 How to Use

1. Start the FastAPI backend.
2. Open LeetCode in Chrome.
3. Solve a coding problem.
4. Submit your solution.
5. Open the submission details page.
6. Once an Accepted verdict is detected, the extension extracts the submitted code.
7. The background service worker forwards the submission to FastAPI.
8. FastAPI uploads the solution to your configured GitHub repository.

Your solution will appear under:

```text
solutions/leetcode/
```

For example:

```text
solutions/
└── leetcode/
    ├── two_sum.cpp
    ├── valid_sudoku.cpp
    └── add_two_numbers.cpp
```

## 🔌 API Reference

### POST `/submissions`

Uploads an accepted coding solution to GitHub.

Example request:

```json
{
  "platform": "leetcode",
  "problem_name": "Two Sum",
  "problem_url": "https://leetcode.com/problems/two-sum/",
  "language": "cpp",
  "code": "#include <iostream>\nusing namespace std;\nint main() { return 0; }",
  "status": "Accepted",
  "problem_statement": ""
}
```

Example successful response:

```json
{
  "message": "Submission uploaded successfully",
  "platform": "leetcode",
  "problem": "Two Sum",
  "status": "Accepted",
  "language": "cpp",
  "github_file_url": "https://github.com/Vedant2003/CodeSync-Solutions/blob/main/solutions/leetcode/two_sum.cpp",
  "commit_url": "https://github.com/Vedant2003/CodeSync-Solutions/commit/your-commit-id"
}
```

### GET `/`

Checks whether the backend is running.

## 🔐 Security Considerations

- GitHub credentials are stored in environment variables.
- The `.env` file is excluded through `.gitignore`.
- GitHub communication uses the official GitHub REST API.
- The backend runs locally and is not intended to be exposed publicly without additional security controls.

## ⚠️ Current Limitations

- Currently designed for LeetCode submissions.
- Requires the LeetCode submission details page to detect the verdict and extract code.
- DOM selectors and verdict detection may need updates if LeetCode changes its interface.
- The backend validates the submitted status field but does not independently verify the verdict with LeetCode.
- Duplicate prevention is limited to successful submissions tracked within the same browser tab.
- The local FastAPI backend must be running for uploads to work.

## 🔮 Future Enhancements

- Support for Codeforces, CodeChef, and GeeksforGeeks.
- Stronger duplicate-submission protection.
- Persistent submission tracking.
- Improved error handling and retry mechanisms.
- Deployment of the backend to a cloud platform.
- Automated testing and CI/CD integration.

## 👨‍💻 Author

**Vedant Agnihotri**

GitHub: [@Vedant2003](https://github.com/Vedant2003)

---

If you find this project useful, consider giving the repository a ⭐.
