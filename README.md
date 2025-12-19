
# Mini Agentic Research Agent

# Project Description

This project is a **Mini Agentic AI Research Agent**.  
It is an autonomous AI system that can **plan, search, analyze, and generate research reports** without human intervention after starting.

The agent follows a step-by-step thinking process and decides what to do next on its own.

##  Key Features

* Autonomous decision making
* Multi step planning and execution
* Uses multiple tools
* Maintains memory across iterations
* Self reflection to check progress
* Budget control to avoid infinite loops
* Works offline using fallback knowledge

## Agent workflow
The agent follows this loop:

**PLAN ->ACT->OBSERVE->DECIDE->STOP**


- **PLAN**: Decide next action
- **ACT**: Perform search or summarization
- **OBSERVE**: Analyze results
- **DECIDE**: Check if goal is completed
- **STOP**: End when task is finished or limit reached

## File structure
```
mini_agentic_researcher/
│
├── agent/
│ ├── agent.py # Main agent logic
│ └── memory.py # Stores agent state
│
├── tools/
│ ├── search.py # Information search
│ ├── summarize.py # Text summarization
│ └── evaluate.py # Goal evaluation
│
├── llm/
│ ├── gemini_llm.py # Gemini API integration
│ └── fallback_llm.py# Offline fallback logic
│
├── data/
│ └── fallback_corpus.py # Offline knowledge
│
└── run_agent.py # Entry point

```

## Requirements

- Python 3.8+
- Internet connection (optional, offline fallback supported)



## Installation

pip install -r requirements.txt

## Configuration

GEMINI_API_KEY=your_api_key_here
LLM_PROVIDER=gemini
MAX_ITERATIONS=5

## How to run

python run_agent.py

(Run with custom goal)

python run_agent.py "Research applications of agentic AI"

# Output
The agent generates:
* Research summary
* Key trends
* Practical use cases
* Self-evaluation report