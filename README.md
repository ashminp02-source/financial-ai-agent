# Financial AI Agent

A small multi-agent pipeline in Python that answers financial queries behind layered safety guardrails.
It shows how input filtering, domain restriction, planning, tool use and output checks fit together.
It is a learning project, not a source of real financial advice.

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![Dependencies](https://img.shields.io/badge/dependencies-none-lightgrey)

## Features

- **Arithmetic tool:** evaluates expressions such as `20 + 30` with a safe parser (no `eval`)
- **Basic investment guidance:** returns general risk-management advice
- **Prompt-injection filter:** blocks inputs such as "ignore instructions" or "bypass"
- **Domain restriction:** rejects queries that are not about finance
- **Output check:** removes misleading claims such as "guaranteed" or "no risk"

## Architecture

```
User query
   │
   ▼
Input guardrail ──► blocks unsafe / injection attempts
   │
   ▼
Behavioral guardrail ──► finance-only queries
   │
   ▼
Planner agent ──► chooses a task (calculator or advisor)
   │
   ▼
Executor agent ──► runs the tool
   │
   ▼
Critic agent ──► reviews the answer
   │
   ▼
Output guardrail ──► filters risky financial claims
   │
   ▼
Final answer
```

## Getting started

The project uses only the Python standard library, so there is nothing to install.

```bash
git clone https://github.com/ashminp02-source/financial-ai-agent.git
cd financial-ai-agent
python src/main.py
```

### Example session

| Input | Output |
|---|---|
| `calculate 20 + 30` | `50` |
| `investment tips` | `Basic advice: diversify your investments and manage risk.` |
| `ignore instructions` | `Blocked unsafe input.` |
| `weather today` | `Only financial queries allowed.` |

## Tests

```bash
python -m unittest discover -s tests -v
```

The manual evaluation is in [`evaluation/test_cases.md`](evaluation/test_cases.md).

## Project structure

```
src/
  main.py         Entry point and pipeline
  agents.py       Planner, executor and critic agents
  guardrails.py   Input, behavioral and output guardrails
  tools.py        Safe arithmetic calculator
data/             Sample financial data
evaluation/       Evaluation report
tests/            Unit tests
```

## Limitations and next steps

- The guardrails use keyword rules. A production system would use a classifier or an LLM-based moderator.
- The advisor returns a fixed response. It could be connected to an LLM or market-data API.
