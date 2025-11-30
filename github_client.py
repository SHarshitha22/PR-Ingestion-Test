import requests
from config import Config

class GitHubClient:
    def __init__(self):
        self.token = Config.GITHUB_TOKEN
        self.repo = Config.GITHUB_REPO
        if not self.repo:
            raise RuntimeError("Config.GITHUB_REPO is not set. Set GITHUB_REPO env or Config.")
        self.base_url = f"https://api.github.com/repos/{self.repo}"
        self.headers = {
            "Authorization": f"token {self.token}" if self.token else "",
            "Accept": "application/vnd.github.v3+json",
        }

    def get_pr_details(self, pr_number):
        url = f"{self.base_url}/pulls/{pr_number}"
        r = requests.get(url, headers=self.headers)
        r.raise_for_status()
        return r.json()

    def get_pr_files(self, pr_number):
        url = f"{self.base_url}/pulls/{pr_number}/files"
        r = requests.get(url, headers=self.headers)
        r.raise_for_status()
        return r.json()
