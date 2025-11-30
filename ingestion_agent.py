from github_client import GitHubClient
from db import Database

class IngestionAgent:
    def __init__(self):
        self.github = GitHubClient()
        self.db = Database()

    def run(self, pr_number):
        print(f"[Ingestion] Processing PR #{pr_number}")

        pr = self.github.get_pr_details(pr_number)
        files = self.github.get_pr_files(pr_number)

        data = {
            "title": pr.get("title"),
            "author": pr.get("user", {}).get("login"),
            "base_branch": pr.get("base", {}).get("ref"),
            "head_branch": pr.get("head", {}).get("ref"),
            "head_sha": pr.get("head", {}).get("sha"),
            "changed_files": files
        }

        self.db.save_agent_output(pr_number, "ingestion_agent", data)
        print("[Ingestion] Saved successfully.")
