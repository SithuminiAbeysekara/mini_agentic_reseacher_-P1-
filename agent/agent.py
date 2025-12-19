import os
from typing import Dict, Any
from dotenv import load_dotenv

from agent.memory import AgentMemory
from tools.search import search
from tools.summarize import summarize
from tools.evaluate import evaluate
from tools.planner import plan
from tools.reflection import reflect
from tools.budget import within_budget

load_dotenv()

MAX_ITERATIONS = int(os.getenv("MAX_ITERATIONS", 5))


class MiniResearchAgent:

    def __init__(self, goal: str):
        self.memory = AgentMemory()
        self.memory.state["goal"] = goal
        self.iteration_log = []

    def run(self) -> Dict[str, Any]:

        print("\n🎯 Initializing agent...")

        self.memory.state["plan"] = plan(self.memory.state["goal"])

        print("📋 Research plan created")
        print("🚀 Beginning autonomous research...\n")

        while True:
            self.memory.state["iteration"] += 1
            iteration_num = self.memory.state["iteration"]

            if not within_budget(iteration_num, MAX_ITERATIONS):
                print(f"\nReached maximum iterations ({MAX_ITERATIONS})")
                break

            print(f" Iteration {iteration_num}: ", end="", flush=True)

            try:
                action_taken = self.act()
                print(action_taken, end="")

                self.observe()

                if self.decide():
                    print(" ✅")
                    print(f"\n Goal achieved in {iteration_num} iterations!")
                    break
                else:
                    print(" Error prone, continuing...")

            except Exception as e:
                error_msg = f"Error in iteration {iteration_num}: {str(e)}"
                print(f" ❌")
                print(f"   Error: {str(e)}")
                self.memory.log_error(error_msg)

                if iteration_num >= MAX_ITERATIONS - 1:
                    break

        print("\n Generating the report...\n")
        return self.final_output()

    def act(self) -> str:

        state = self.memory.state

        if not state["trends"] or len(state["trends"]) < 3:
            results = search("agentic ai trends 2025")
            for result in results:
                self.memory.add_observation(result)
            return "Searching trends → "

        elif not state["use_cases"] or len(state["use_cases"]) < 2:
            results = search("enterprise agentic ai use cases")
            for result in results:
                self.memory.add_observation(result)
            return "Searching use cases → "
        else:
            return "Processing → "

    def observe(self) -> None:

        observations = self.memory.state["observations"]

        if observations:
            print(f"Found {len(observations)} sources → ", end="", flush=True)

    def decide(self) -> bool:

        state = self.memory.state

        if len(state["trends"]) < 3 and state["observations"]:
            trends = summarize(state["observations"], 3 - len(state["trends"]))
            for trend in trends:
                self.memory.add_trend(trend)
            self.memory.clear_observations()
            print(f"Extracted {len(trends)} trends", end="", flush=True)

        elif len(state["use_cases"]) < 2 and state["observations"]:
            use_cases = summarize(
                state["observations"], 2 - len(state["use_cases"]))
            for use_case in use_cases:
                self.memory.add_use_case(use_case)
            self.memory.clear_observations()
            print(f"Extracted {len(use_cases)} use cases", end="", flush=True)

        state["reflection"] = reflect(state)

        goal_achieved = evaluate(state)

        return goal_achieved

    def final_output(self) -> Dict[str, Any]:

        state = self.memory.state

        return {
            "goal": state["goal"],
            "iterations": state["iteration"],
            "max_iterations": MAX_ITERATIONS,
            "status": "completed" if evaluate(state) else "incomplete",
            "trends": state["trends"],
            "use_cases": state["use_cases"],
            "reflection": state["reflection"],
            "errors": state["errors"]
        }
