
from typing import Dict, Any


def evaluate(state: Dict[str, Any]) -> bool:

    print(f"\n[TOOL: EVALUATE]")

    trends_complete = len(state["trends"]) >= 3
    use_cases_complete = len(state["use_cases"]) >= 2

    print(
        f"  Trends: {len(state['trends'])}/3 {'PASSED' if trends_complete else 'FAILED'}")
    print(
        f"  Use cases: {len(state['use_cases'])}/2 {'PASSED' if use_cases_complete else 'FAILED'}")

    goal_achieved = trends_complete and use_cases_complete

    return goal_achieved
