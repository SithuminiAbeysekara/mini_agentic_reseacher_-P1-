from typing import List, Optional, Dict, Any


def plan(goal: str, reflection: Optional[Dict[str, Any]] = None) -> List[str]:

    print(f"\n[TOOL: PLANNER]")
    print(f"Goal: {goal}")

    steps = [
        "Search for relevant information",
        "Extract key trends and insights",
        "Identify practical use cases",
        "Summarize and validate findings",
        "Evaluate completeness"
    ]

    if reflection and reflection.get("status") == "fail":
        print("  Adjusting plan based on reflection issues")
        issues = reflection.get("issues", [])

        if "Insufficient trends" in issues:
            steps.insert(0, "Refine trend search strategy")
        if "Insufficient use cases" in issues:
            steps.insert(0, "Expand use case search")

    print(f"  Generated {len(steps)} action steps")
    for idx, step in enumerate(steps, 1):
        print(f"    {idx}. {step}")

    return steps
