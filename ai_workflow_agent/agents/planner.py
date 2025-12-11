from typing import List, Literal, Dict, Any
from pydantic import BaseModel, Field
import os
import sys

# Add parent directory to path to import config
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import config

class Task(BaseModel):
    action: Literal["send_email", "create_task"] = Field(description="The action to perform")
    inputs: Dict[str, Any] = Field(description="The inputs for the action. For send_email: to, subject, body. For create_task: title, description, due_date.")

class Plan(BaseModel):
    tasks: List[Task] = Field(description="List of tasks to execute")

class PlannerAgent:
    def __init__(self):
        api_key = config.OPENAI_API_KEY
        self.llm = None
        if api_key:
            try:
                from langchain_openai import ChatOpenAI
                self.llm = ChatOpenAI(model=config.MODEL_NAME, temperature=0)
            except Exception as e:
                print(f"Warning: Could not initialize ChatOpenAI: {e}")
                self.llm = None

    def create_plan(self, email_text: str) -> dict:
        if not self.llm:
            print("Warning: No OpenAI API Key found. Returning mock plan.")
            # Simple mock logic based on keywords
            if "meeting" in email_text.lower():
                 return {
                    "tasks": [
                        {
                            "action": "create_task",
                            "inputs": {"title": "Follow up on meeting", "description": "Schedule a follow up", "due_date": "2023-11-01"}
                        }
                    ]
                }
            return {
                "tasks": [
                    {
                        "action": "send_email",
                        "inputs": {"to": "sender@example.com", "subject": "Re: Inquiry", "body": "Received your email."}
                    }
                ]
            }

        from langchain_core.prompts import ChatPromptTemplate
        
        structured_llm = self.llm.with_structured_output(Plan)
        
        system_prompt = """You are an AI Planner Agent.
        Your goal is to extract actionable tasks from emails.
        
        Available tools:
        1. send_email(to: str, subject: str, body: str)
        2. create_task(title: str, description: str, due_date: str)
        
        Analyze the email and generate a JSON plan with a list of tasks.
        """
        
        prompt = ChatPromptTemplate.from_messages([
            ("system", system_prompt),
            ("user", "{input}")
        ])
        
        chain = prompt | structured_llm
        result = chain.invoke({"input": email_text})
        return result.model_dump()
