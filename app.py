print("Running ingestion agent...")

from ingestion_agent import IngestionAgent
import os

pr_number = int(os.getenv("PR_NUMBER", "1"))

agent = IngestionAgent()
agent.run(pr_number)

print("Test PR ingestion running")

print("Ingestion completed.")
