import json

def create_task(title: str, description: str, due_date: str) -> str:
    """
    Creates a task in the task management system.
    
    Args:
        title (str): The title of the task.
        description (str): The description of the task.
        due_date (str): The due date of the task (YYYY-MM-DD).
        
    Returns:
        str: A JSON string containing the created task details.
    """
    task = {
        "id": "task_12345", 
        "title": title,
        "description": description,
        "due_date": due_date,
        "status": "created"
    }
    
    print(f"--- TASK CREATED ---")
    print(f"Title: {title}")
    print(f"Due Date: {due_date}")
    print(f"--------------------")
    
    return json.dumps(task)
