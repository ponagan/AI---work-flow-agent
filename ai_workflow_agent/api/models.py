from pydantic import BaseModel
from typing import Dict, Any, List, Optional

class EmailInput(BaseModel):
    email: str

class PlanInput(BaseModel):
    plan: Dict[str, Any]

class TaskResult(BaseModel):
    action: str
    result: str

class ExecutionResponse(BaseModel):
    status: str
    logs: List[Dict[str, Any]]

class RunEmailResponse(BaseModel):
    plan: Dict[str, Any]
    execution_result: List[Dict[str, Any]]
