from typing import Dict, Any, List


def reflect(state: Dict[str, Any]) -> Dict[str, Any]:

    print(f"\n[TOOL: REFLECTION]")

    issues: List[str] = []

    trends_count = len(state["trends"])
    if trends_count < 3:
        issues.append(f"Insufficient trends ({trends_count}/3)")

    use_cases_count = len(state["use_cases"])
    if use_cases_count < 2:
        issues.append(f"Insufficient use cases ({use_cases_count}/2)")

    if not state["observations"] and issues:
        issues.append(
            "No new observations - may need different search strategy")

    status = "pass" if not issues else "fail"

    reflection = {
        "status": status,
        "issues": issues,
        "iteration": state["iteration"],
        "quality_score": _calculate_quality_score(state)
    }

    print(f"  Status: {status}")
    if issues:
        print(f"  Issues found: {len(issues)}")
        for issue in issues:
            print(f"    - {issue}")
    else:
        print("  No issues detected")

    return reflection


def _calculate_quality_score(state: Dict[str, Any]) -> float:

    score = 0.0

    trends_score = min(len(state["trends"]) / 3.0, 1.0) * 0.5
    score += trends_score

    use_cases_score = min(len(state["use_cases"]) / 2.0, 1.0) * 0.5
    score += use_cases_score

    return round(score, 2)
