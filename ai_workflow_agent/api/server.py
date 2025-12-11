from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import sys
import os

# Add parent directory to path to import agents
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agents.planner import PlannerAgent
from agents.executor import ExecutorAgent
from api.models import EmailInput, PlanInput, ExecutionResponse, RunEmailResponse

app = FastAPI(title="AI Workflow Agent API")

# CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize Agents
planner = PlannerAgent()
executor = ExecutorAgent()

@app.get("/health")
async def health_check():
    return {"status": "ok"}

@app.post("/plan")
async def create_plan(input_data: EmailInput):
    try:
        plan = planner.create_plan(input_data.email)
        return plan
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/execute")
async def execute_plan(input_data: PlanInput):
    try:
        results = executor.execute_plan(input_data.plan)
        return {"status": "success", "logs": results}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/run-email", response_model=RunEmailResponse)
async def run_email(input_data: EmailInput):
    try:
        # 1. Plan
        plan = planner.create_plan(input_data.email)
        
        # 2. Execute
        results = executor.execute_plan(plan)
        
        return {
            "plan": plan,
            "execution_result": results
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
