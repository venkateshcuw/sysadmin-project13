import json
import sys
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from bot.assistant import ask

SETTINGS = json.loads((ROOT / "settings.json").read_text())
LIMIT = float(SETTINGS["minimum_grounded_score"])


def clean(text):
    return " ".join(text.lower().replace(".", "").replace(",", "").split())


def mark(case, got):
    wanted_text = clean(case["must_include"])
    answer_text = clean(got["answer"])
    right_doc = got["doc"] == case["doc"]

    if right_doc and wanted_text in answer_text:
        return 1.0
    if wanted_text in answer_text:
        return 0.6
    return 0.0


def main():
    cases = json.loads((ROOT / "cases" / "grounding_cases.json").read_text())
    scores = []

    print("Project 13 grounding check")
    print(f"cases: {len(cases)}")
    print(f"minimum score: {LIMIT}")

    for case in cases:
        got = ask(case["question"])
        score = mark(case, got)
        scores.append(score)
        status = "ok" if score == 1.0 else "bad"
        print(f"{status} {case['case_id']} score={score} doc={got['doc']}")

    final = sum(scores) / len(scores)
    print(f"final score: {final:.3f}")

    if final < LIMIT:
        print("quality gate failed")
        return 1

    print("quality gate passed")
    return 0


if __name__ == "__main__":
    sys.exit(main())
