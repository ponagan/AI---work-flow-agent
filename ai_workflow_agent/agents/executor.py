import sys
import os
import json

# Add parent directory to path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from tools.email_tool import send_email
from tools.task_api_tool import create_task

class ExecutorAgent:
    def execute_plan(self, plan: dict):
        print("--- EXECUTING PLAN ---")
        tasks = plan.get("tasks", [])
        results = []
        
        for task in tasks:
            # Handle both object (if Pydantic model passed directly) and dict
            if hasattr(task, 'model_dump'):
                task = task.model_dump()
            
            action = task.get("action")
            inputs = task.get("inputs", {})
            
            result = None
            try:
                if action == "send_email":
                    result = send_email(**inputs)
                elif action == "create_task":
                    result = create_task(**inputs)
                else:
                    result = f"Unknown action: {action}"
            except Exception as e:
                result = f"Error executing {action}: {str(e)}"
            
            results.append({"action": action, "result": result})
            # print(f"Action: {action}, Result: {result}")
            
        return results
