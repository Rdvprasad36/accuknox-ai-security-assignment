"""Calculate student-score averages and save a bar chart."""

import json
import math
import os
from pathlib import Path
from statistics import fmean
from typing import Any

import matplotlib.pyplot as plt
import requests

FIXTURE_PATH = Path(__file__).parent / "data" / "student_scores.json"
OUTPUT_PATH = Path("student_scores.png")


def load_students() -> list[dict[str, Any]]:
    api_url = os.environ.get("STUDENT_SCORE_API_URL")
    if api_url:
        response = requests.get(api_url, timeout=15)
        response.raise_for_status()
        payload: Any = response.json()
    else:
        with FIXTURE_PATH.open(encoding="utf-8") as fixture:
            payload = json.load(fixture)

    if isinstance(payload, dict):
        payload = payload.get("students")
    if not isinstance(payload, list):
        raise ValueError("Expected a list of student records")
    return payload


def main() -> None:
    students = load_students()
    if not students:
        raise ValueError("No student scores were provided")

    names: list[str] = []
    scores: list[float] = []
    for student in students:
        if not isinstance(student, dict):
            raise ValueError("Each student record must be an object")
        name = student.get("name")
        score = student.get("score")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Each student must have a non-empty name")
        if not isinstance(score, (int, float)) or isinstance(score, bool):
            raise ValueError(f"Score for {name!r} must be numeric")
        if not math.isfinite(score):
            raise ValueError(f"Score for {name!r} must be finite")
        names.append(name.strip())
        scores.append(float(score))

    print(f"Average score: {fmean(scores):.2f}")
    plt.figure(figsize=(8, 4))
    plt.bar(names, scores)
    plt.xlabel("Students")
    plt.ylabel("Scores")
    plt.title("Student Test Scores")
    plt.xticks(rotation=30, ha="right")
    plt.tight_layout()
    plt.savefig(OUTPUT_PATH)
    plt.close()
    print(f"Chart saved to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
