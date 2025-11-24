# src/evaluation.py
import json
import time
from pathlib import Path
from .crew_setup import crew
from .config import PAPER_RANKER_WEIGHTS

FEEDBACK_FILE = Path("data/feedback.json")

TEST_TOPICS = [
    "Large language models in healthcare diagnostics",
    "Reinforcement learning for robot navigation",
    "Bias and fairness in facial recognition systems",
    "Federated learning for medical data",
    "Explainable AI for credit scoring"
]

def run_benchmark():
    results = []
    for topic in TEST_TOPICS:
        start = time.time()
        try:
            output = crew.kickoff(inputs={"topic": topic})
            duration = time.time() - start
            # For now, ask user to rate quality 1-5 manually
            print(f"\n===== TOPIC: {topic} =====")
            print(output[:500], "...\n")  # preview
            rating = int(input(f"Rate quality for '{topic}' (1-5): "))
            results.append({
                "topic": topic,
                "duration_sec": duration,
                "rating": rating
            })
        except Exception as e:
            results.append({
                "topic": topic,
                "duration_sec": None,
                "rating": 1,
                "error": str(e)
            })
    save_feedback(results)
    adjust_ranker_weights(results)


def save_feedback(results):
    FEEDBACK_FILE.parent.mkdir(exist_ok=True)
    if FEEDBACK_FILE.exists():
        existing = json.loads(FEEDBACK_FILE.read_text())
    else:
        existing = []
    existing.extend(results)
    FEEDBACK_FILE.write_text(json.dumps(existing, indent=2))


def adjust_ranker_weights(results):
    """
    Very simple RL-style adaptation:
    - Compute average rating
    - If low (<3), increase relevance weight.
    - If high (>4), slightly favor recency.
    """
    avg_rating = sum(r["rating"] for r in results if r.get("rating")) / max(
        1, len([r for r in results if r.get("rating")])
    )
    print(f"\nAverage rating: {avg_rating:.2f}")
    rel = PAPER_RANKER_WEIGHTS["relevance"]
    rec = PAPER_RANKER_WEIGHTS["recency"]
    src = PAPER_RANKER_WEIGHTS["source"]

    if avg_rating < 3:
        rel = min(0.7, rel + 0.1)
        rec = max(0.2, rec - 0.05)
        print("→ Low ratings; increasing relevance weight.")
    elif avg_rating > 4:
        rec = min(0.5, rec + 0.05)
        print("→ High ratings; slightly increasing recency weight.")

    # normalize to sum ~1
    total = rel + rec + src
    rel /= total
    rec /= total
    src /= total

    print(f"New weights: relevance={rel:.2f}, recency={rec:.2f}, source={src:.2f}")
    # In a real system you'd persist these; for the assignment, describe this in your doc.

if __name__ == "__main__":
    run_benchmark()
