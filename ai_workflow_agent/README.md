# AI Workflow Agent

An autonomous workflow automation system that reads emails, extracts actionable tasks using NLP and structured function-calling, generates stepwise execution plans, and executes them using connected tools.

## Features
- **Planner Agent**: Analyzes emails and creates structured plans.
- **Executor Agent**: Executes the plans using available tools.
- **Tools**: Email sender and Task management API (Mock implementations).

## Installation

1. Clone the repository.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set up environment variables in a `.env` file (optional for mock mode, required for real OpenAI calls):
   ```
   OPENAI_API_KEY=your_key_here
   ```

## Usage

### CLI Mode
Run the main application:
```bash
python main.py
```

### API Mode
Start the API server:
```bash
uvicorn api.server:app --reload
```
(Run this command from inside the `ai_workflow_agent` directory)

#### API Endpoints

**POST /plan**
- Input: `{"email": "email body"}`
- Output: JSON plan

**POST /execute**
- Input: `{"plan": {...}}`
- Output: Execution logs

**POST /run-email**
- Input: `{"email": "email body"}`
- Output: Plan and execution results

**GET /health**
- Check server status.

## Structure
- `agents/`: Contains Planner and Executor agents.
- `tools/`: Contains Email and Task API tools.
- `data/`: Contains sample data (emails.csv).
- `api/`: Contains FastAPI server and models.
