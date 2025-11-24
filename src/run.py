# src/run.py
import sys
from .crew_setup import crew

def main():
    if len(sys.argv) < 2:
        print("Usage: python -m src.run \"Your research topic here\"")
        sys.exit(1)

    topic = sys.argv[1]
    print(f"\n>>> Running LitReview Copilot for topic: {topic}\n")

    result = crew.kickoff(inputs={"topic": topic})
    print("\n===== LITERATURE REVIEW OUTPUT =====\n")
    print(result)

if __name__ == "__main__":
    main()
