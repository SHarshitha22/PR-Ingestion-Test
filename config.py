import os

class Config:
    GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")
    # You can set GITHUB_REPO to owner/repo when testing locally in env
    GITHUB_REPO = os.getenv("GITHUB_REPO")
