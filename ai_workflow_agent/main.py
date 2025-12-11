import pandas as pd
import os
import sys


sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.planner import PlannerAgent
from agents.executor import ExecutorAgent
import config

def main():
    print("Starting AI Workflow Agent...")
    
   
    base_dir = os.path.dirname(os.path.abspath(__file__))
    emails_path = os.path.join(base_dir, "data", "emails.csv")
    
    if not os.path.exists(emails_path):
        print(f"Error: {emails_path} not found.")
        return

    try:
        df = pd.read_csv(emails_path)
    except Exception as e:
        print(f"Error reading CSV: {e}")
        return
    
  
    planner = PlannerAgent()
    executor = ExecutorAgent()
    
    print(f"Loaded {len(df)} emails.")
    
    for index, row in df.iterrows():
        email_id = row['id']
        sender = row['sender']
        subject = row['subject']
        body = row['body']
        
        print(f"\n{'='*50}")
        print(f"Processing Email ID: {email_id} from {sender}")
        print(f"Subject: {subject}")
        print(f"{'='*50}")
        
    
        email_text = f"From: {sender}\nSubject: {subject}\nBody: {body}"
        print("Planner Agent: Analyzing...")
        try:
            plan = planner.create_plan(email_text)
            print(f"Plan Generated: {plan}")
        except Exception as e:
            print(f"Error generating plan: {e}")
            continue
        
      
        print("Executor Agent: Executing...")
        try:
            results = executor.execute_plan(plan)
        except Exception as e:
            print(f"Error executing plan: {e}")
            continue
        
        print("Execution Results:")
        for res in results:
            print(f" - {res['action']}: {res['result']}")
            
    print("\nAll emails processed.")

if __name__ == "__main__":
    main()
