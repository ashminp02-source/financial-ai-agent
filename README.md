# Financial AI Agent

## Overview
This project is a simple financial AI agent built using Python. It uses multiple agents and guardrails to process queries safely.

## Features
- Performs basic financial calculations
- Provides simple investment advice
- Blocks unsafe inputs
- Restricts non-financial queries

## Project Structure
- src/
  - main.py → Main execution file
  - agents.py → Agent logic
  - guardrails.py → Safety rules
  - tools.py → Calculator function
- data/
  - financial_data.txt
- evaluation/
  - test_cases.md

## How to Run
```bash
cd src
python main.py

## Example Output
20
Blocked unsafe input.
Only financial queries allowed.

## Architecture

User Query
   ↓
Input Guardrail
   ↓
Behavioral Guardrail
   ↓
Planner Agent
   ↓
Executor Agent → Tool (Calculator)
   ↓
Critic Agent
   ↓
Output Guardrail
   ↓
Final Answer

## Guardrails

- Input Guardrail: Blocks unsafe queries like hacking or prompt injection
- Behavioral Guardrail: Restricts queries to financial domain only
- Output Guardrail: Prevents misleading claims like "guaranteed profit"