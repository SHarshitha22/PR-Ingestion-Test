from github_client import GitHubClient 
from db import Database

class IngestionAgent:
    def __init__(self):
        self.github = GitHubClient()
        self.db = Database()

    def run(self, pr_number):
        try:
            print(f"[Ingestion] Processing PR #{pr_number}")

            pr = self.github.get_pr_details(pr_number)
            files = self.github.get_pr_files(pr_number)

            formatted_files = [
                {
                    "filename": f.get("filename"),
                    "status": f.get("status"),
                    "additions": f.get("additions"),
                    "deletions": f.get("deletions"),
                    "changes": f.get("changes"),
                    "patch": f.get("patch")
                }
                for f in files
            ]

            data = {
                "title": pr.get("title"),
                "author": pr.get("user", {}).get("login"),
                "base_branch": pr.get("base", {}).get("ref"),
                "head_branch": pr.get("head", {}).get("ref"),
                "head_sha": pr.get("head", {}).get("sha"),
                "changed_files": formatted_files
            }

            self.db.save_agent_output(pr_number, "ingestion_agent", data)
            print("[Ingestion] Saved successfully.")

        except Exception as e:
            print(f"[Ingestion] ERROR: {e}")
