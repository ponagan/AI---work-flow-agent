#!/usr/bin/env python
"""Quick test of mock mode"""
import sys
import os

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from agents.planner import PlannerAgent
from agents.executor import ExecutorAgent

# Test email
test_email = """From: boss@company.com
Subject: Project Deadline
Body: Please ensure the project is completed by Friday. Also create a task for the team review."""

print("Testing Mock Mode...")
print("=" * 60)

# Test planner in mock mode
planner = PlannerAgent()
print("\n1. Creating plan from email...")
plan = planner.create_plan(test_email)
print(f"Plan: {plan}")

# Test executor
executor = ExecutorAgent()
print("\n2. Executing plan...")
results = executor.execute_plan(plan)

print("\n3. Results:")
for res in results:
    print(f"   Action: {res['action']}")
    print(f"   Result: {res['result']}")

print("\n" + "=" * 60)
print("Mock mode test complete!")
