import pandas as pd
import os
import sys


sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.planner import PlannerAgent
from agents.executor import ExecutorAgent
import config

print("[DEBUG] Starting AI Workflow Agent...", flush=True)

base_dir = os.path.dirname(os.path.abspath(__file__))
emails_path = os.path.join(base_dir, "data", "emails.csv")

print(f"[DEBUG] Looking for emails at: {emails_path}", flush=True)

if not os.path.exists(emails_path):
    print(f"Error: {emails_path} not found.")
    sys.exit(1)

try:
    df = pd.read_csv(emails_path)
    print(f"[DEBUG] Loaded {len(df)} emails", flush=True)
except Exception as e:
    print(f"Error reading CSV: {e}")
    sys.exit(1)


print("[DEBUG] Initializing agents...", flush=True)
planner = PlannerAgent()
executor = ExecutorAgent()

print(f"[DEBUG] Processing {len(df)} emails...", flush=True)

for index, row in df.iterrows():
    email_id = row['id']
    sender = row['sender']
    subject = row['subject']
    body = row['body']
    
    print(f"\n{'='*50}")
    print(f"Processing Email ID: {email_id} from {sender}")
    print(f"Subject: {subject}")
    print(f"{'='*50}")
    sys.stdout.flush()
    
   
    email_text = f"From: {sender}\nSubject: {subject}\nBody: {body}"
    print("Planner Agent: Analyzing...", flush=True)
    try:
        plan = planner.create_plan(email_text)
        print(f"Plan Generated: {plan}", flush=True)
    except Exception as e:
        print(f"Error generating plan: {e}", flush=True)
        continue
    
   
    print("Executor Agent: Executing...", flush=True)
    try:
        results = executor.execute_plan(plan)
    except Exception as e:
        print(f"Error executing plan: {e}", flush=True)
        continue
    
  
    print("Execution Results:")
    for res in results:
        print(f" - {res['action']}: {res['result']}")
    sys.stdout.flush()
    
print("\nAll emails processed.", flush=True)
