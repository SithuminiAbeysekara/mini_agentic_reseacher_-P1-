def within_budget(iteration: int, max_iterations: int) -> bool:

    within = iteration <= max_iterations

    if not within:
        print(f"\n[TOOL: BUDGET CHECK]")
        print(f"  Current: {iteration}")
        print(f"  Maximum: {max_iterations}")
        print(f"  Status: EXCEEDED ✗")

    return within
