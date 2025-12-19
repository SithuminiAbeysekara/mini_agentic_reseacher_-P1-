from typing import Dict, Any


class AgentMemory:

    def __init__(self):
        """Initialize agent memory with default state."""
        self.state: Dict[str, Any] = {
            "goal": "",
            "plan": [],
            "observations": [],
            "trends": [],
            "use_cases": [],
            "reflection": None,
            "iteration": 0,
            "errors": []
        }

    def add_observation(self, observation: str) -> None:
        if observation and observation not in self.state["observations"]:
            self.state["observations"].append(observation)

    def add_trend(self, trend: str) -> None:
        if trend and trend not in self.state["trends"]:
            self.state["trends"].append(trend)

    def add_use_case(self, use_case: str) -> None:
        if use_case and use_case not in self.state["use_cases"]:
            self.state["use_cases"].append(use_case)

    def clear_observations(self) -> None:
        self.state["observations"].clear()

    def log_error(self, error: str) -> None:
        self.state["errors"].append({
            "iteration": self.state["iteration"],
            "error": error
        })

    def get_summary(self) -> Dict[str, Any]:
        return {
            "iteration": self.state["iteration"],
            "trends_count": len(self.state["trends"]),
            "use_cases_count": len(self.state["use_cases"]),
            "observations_count": len(self.state["observations"]),
            "errors_count": len(self.state["errors"])
        }
