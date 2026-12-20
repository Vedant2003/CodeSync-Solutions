
import re

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import Literal

from backend.github_service import upload_file


app = FastAPI(
    title="CodeSync API",
    description="Automatically sync accepted coding solutions to GitHub",
    version="1.0.0"
)


class Submission(BaseModel):
    platform: Literal[
        "leetcode",
        "gfg",
        "codeforces",
        "codechef"
    ]

    problem_name: str = Field(min_length=1, max_length=150)
    problem_url: str
    language: str
    code: str = Field(min_length=1)
    status: Literal["Accepted"]
    problem_statement: str = ""


def create_file_name(problem_name: str) -> str:
    """Convert problem name into a safe filename."""

    file_name = problem_name.lower().strip()
    file_name = re.sub(r"[^a-z0-9]+", "_", file_name)
    file_name = file_name.strip("_")

    if not file_name:
        raise ValueError("Invalid problem name")

    return file_name


@app.get("/")
def home():
    return {
        "message": "Welcome to CodeSync API",
        "status": "running"
    }


@app.post("/submissions")
def receive_submission(submission: Submission):

    # Generate a safe filename.
    try:
        file_name = create_file_name(submission.problem_name)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error))

    # Determine file extension.
    language_extensions = {
        "cpp": ".cpp",
        "c++": ".cpp",
        "python": ".py",
        "java": ".java"
    }

    extension = language_extensions.get(
        submission.language.lower()
    )

    if not extension:
        raise HTTPException(
            status_code=400,
            detail="Unsupported programming language"
        )

    # Create GitHub repository path.
    file_path = (
        f"solutions/{submission.platform}/"
        f"{file_name}{extension}"
    )

    # Generate commit message.
    commit_message = (
        f"CodeSync: Add {submission.problem_name} "
        f"from {submission.platform}"
    )

    # Upload accepted solution to GitHub.
    try:
        result = upload_file(
            file_path=file_path,
            content=submission.code,
            commit_message=commit_message
        )

    except Exception as error:
        raise HTTPException(
            status_code=502,
            detail=f"GitHub upload failed: {str(error)}"
        )

    return {
        "message": "Submission uploaded successfully",
        "platform": submission.platform,
        "problem": submission.problem_name,
        "status": submission.status,
        "language": submission.language,
        "github_file_url": result["content"]["html_url"],
        "commit_url": result["commit"]["html_url"]
    }
