
from dotenv import load_dotenv
from langsmith import Client
from datetime import datetime, timezone

load_dotenv()

client = Client()

run_id = "01a23b36-cee8-7532-9d05-04f5e7dc51e9"

client.update_run(
    run_id=run_id,
    end_time=datetime.now(timezone.utc),
    error="Manually closed: execution is no longer active."
)

print("Trace marked as finished with an error.")
