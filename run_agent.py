import sys
from agent.agent import MiniResearchAgent


def print_separator(char="=", length=80):
    print(char * length)


def print_header(title):
    print_separator()
    padding = (80 - len(title)) // 2
    print(" " * padding + title)
    print_separator()


def print_section(title, emoji=""):
    print(f"\n{emoji} {title}")
    print("-" * 80)


def print_final_report(output):

    # Header part
    print("\n")
    print_header("FINAL RESEARCH REPORT")

    # Goal
    print_section("RESEARCH GOAL", "🎯")
    print(f"{output['goal']}")

    # Summary of agent execution
    print_section("EXECUTION SUMMARY", "📊")
    status_symbol = "✅" if output['status'] == 'completed' else "⚠️"
    print(f"  Status:     {status_symbol} {output['status'].upper()}")
    print(
        f"  Iterations: {output['iterations']}/{output.get('max_iterations', '?')}")

    if output.get('reflection'):
        quality = output['reflection'].get('quality_score', 0)
        quality_bar = "█" * int(quality * 10) + "-" * (10 - int(quality * 10))
        print(f"  Quality:    [{quality_bar}] {quality * 100:.0f}%")

    # Trends part
    print_section("KEY TRENDS IN AGENTIC AI", "🔍")
    if output['trends']:
        for idx, trend in enumerate(output['trends'], 1):
            print(f"\n  Trend {idx}:")
            wrapped = wrap_text(trend, 75, "    ")
            print(wrapped)
    else:
        print("  No trends identified.")

    # Use cases part
    print_section("PRACTICAL USE CASES", "💼")
    if output['use_cases']:
        for idx, use_case in enumerate(output['use_cases'], 1):
            print(f"\n  Use Case {idx}:")
            wrapped = wrap_text(use_case, 75, "    ")
            print(wrapped)
    else:
        print("  No use cases identified.")

    if output.get('reflection') and output['reflection'].get('issues'):
        print_section("REFLECTION & ISSUES", "💭")
        for issue in output['reflection']['issues']:
            print(f"  ⚠️  {issue}")

    if output.get('errors'):
        print_section("ERRORS & WARNINGS", "⚠️")
        for error in output['errors']:
            print(f"  [{error['iteration']}] {error['error']}")

    # footer part
    print("\n")
    print_separator()
    print(f"{'Report generated successfully':^80}")
    print_separator()
    print()


def wrap_text(text, width=75, indent=""):

    words = text.split()
    lines = []
    current_line = []
    current_length = 0

    for word in words:
        word_length = len(word)

        if current_length + word_length + len(current_line) > width:
            if current_line:
                lines.append(indent + " ".join(current_line))
                current_line = [word]
                current_length = word_length
        else:
            current_line.append(word)
            current_length += word_length

    if current_line:
        lines.append(indent + " ".join(current_line))

    return "\n".join(lines)


def print_progress_bar(iteration, total, prefix="Progress"):
    percent = iteration / total
    filled = int(50 * percent)
    bar = "█" * filled + "░" * (50 - filled)
    print(
        f"\r{prefix}: [{bar}] {percent*100:.0f}% ({iteration}/{total})", end="", flush=True)


def main():

    print("\n")
    print_header("MINI AGENTIC RESEARCH AGENT")
    print("\n  🤖 Autonomous AI Research System")

    print_separator()

    default_goal = (
        "Summarize 3 key trends in Agentic AI systems in 2025 "
        "and provide 2 practical use cases for a mid-size tech company."
    )

    if len(sys.argv) > 1:
        goal = " ".join(sys.argv[1:])
        print(f"\n📝 Custom Goal: {goal}\n")
    else:
        goal = default_goal
        print(f"\n📝 Default Goal: {goal}\n")

    print_separator()
    print()

    try:
        agent = MiniResearchAgent(goal=goal)

        print("🚀 Starting agent execution...\n")

        output = agent.run()

        print_final_report(output)

        if output['status'] == 'completed':
            print("Research completed successfully!\n")
            return 0
        else:
            print("Research completed with limitations.\n")
            return 1

    except KeyboardInterrupt:
        print("\n")
        print_separator()
        print("Agent execution interrupted by user")
        print_separator()
        print()
        return 130

    except Exception as e:
        print("\n")
        print_separator()
        print(f"FATAL ERROR")
        print_separator()
        print(f"\nError: {str(e)}\n")

        if "--debug" in sys.argv:
            import traceback
            print("\nFull Traceback:")
            print_separator("-")
            traceback.print_exc()
            print_separator("-")
        else:
            print("(Run with --debug flag for detailed error information)")

        print()
        return 1


if __name__ == "__main__":
    sys.exit(main())
