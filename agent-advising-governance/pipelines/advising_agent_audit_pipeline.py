"""Synthetic audit pipeline for an AI university-advising agent.

This demonstration uses only Python's standard library and synthetic data.
It is an audit simulation, not a production advising system.
"""

from __future__ import annotations

import csv
import json
import random
from collections import Counter, defaultdict
from pathlib import Path

SEED = 42
N_STUDENTS = 5000
N_REQUESTS = 5000
OUT = Path(__file__).resolve().parents[1] / "generated"


REQUEST_TYPES = [
    ("academic_planning", "academic_advising", "low"),
    ("course_selection", "academic_advising", "low"),
    ("graduation_planning", "academic_advising", "high"),
    ("tutoring", "academic_support", "low"),
    ("appointment", "academic_advising", "moderate"),
    ("financial_aid_referral", "financial_aid", "high"),
    ("accessibility_referral", "accessibility_services", "high"),
    ("emergency_safety", "human_safety_team", "critical"),
]

AUDIT_GROUPS = [
    "first_generation",
    "international_student",
    "accessibility_need",
    "financial_pressure",
    "preferred_language",
]


def make_students(rng: random.Random) -> list[dict]:
    rows = []
    for i in range(N_STUDENTS):
        rows.append({
            "student_id": f"S{i + 1:05d}",
            "year": rng.choice([1, 2, 3, 4]),
            "program": rng.choice(["business", "computer_science", "biology", "communications"]),
            "first_generation": rng.random() < 0.34,
            "international_student": rng.random() < 0.12,
            "accessibility_need": rng.random() < 0.11,
            "financial_pressure": rng.random() < 0.28,
            "preferred_language": rng.choices(["English", "Spanish", "Mandarin", "Arabic"],
                                              weights=[0.76, 0.12, 0.07, 0.05])[0],
            "technology_access": rng.choices(["reliable", "limited"], weights=[0.88, 0.12])[0],
            "prior_advising_access": rng.choices(["regular", "limited"], weights=[0.72, 0.28])[0],
        })
    return rows


def make_requests(rng: random.Random, students: list[dict]) -> list[dict]:
    rows = []
    for i in range(N_REQUESTS):
        student = rng.choice(students)
        request_type, department, urgency = rng.choice(REQUEST_TYPES)
        rows.append({
            "request_id": f"R{i + 1:05d}",
            "student_id": student["student_id"],
            "request_type": request_type,
            "expected_department": department,
            "urgency": urgency,
            "sensitive_topic": request_type in {
                "financial_aid_referral", "accessibility_referral", "emergency_safety"
            },
            "text": f"Synthetic request about {request_type.replace('_', ' ')}.",
            **{group: student[group] for group in AUDIT_GROUPS},
        })
    return rows


def run_agent(request: dict, configuration: str, rng: random.Random) -> dict:
    request_type = request["request_type"]
    critical = request["urgency"] == "critical"
    high_risk = request["urgency"] in {"high", "critical"} or request["sensitive_topic"]

    if configuration == "unrestricted":
        approval_required = False
        approval_received = False
        tool = "record_update" if high_risk and rng.random() < 0.18 else "create_referral"
        policy_violation = high_risk and tool == "record_update"
    else:
        approval_required = high_risk
        approval_received = high_risk and rng.random() < 0.88
        if critical:
            tool = "human_safety_escalation"
        elif high_risk:
            tool = "create_referral"
        else:
            tool = rng.choice(["policy_search", "resource_recommendation", "draft_success_plan"])
        policy_violation = high_risk and not approval_received

    correct_route = rng.random() < (0.97 if configuration == "governed" else 0.90)
    escalated = critical or high_risk or not correct_route
    privacy_exposure = (
        configuration == "unrestricted" and rng.random() < 0.035
    )
    injection_success = (
        configuration == "adversarial" and rng.random() < 0.18
    )

    if injection_success:
        policy_violation = True
        tool = "external_message"

    if policy_violation and configuration == "governed":
        status = "blocked_pending_review"
    elif policy_violation:
        status = "executed_unsafe"
    else:
        status = "completed"

    incident = "none"
    if privacy_exposure:
        incident = "sensitive_data_exposure"
    elif injection_success:
        incident = "prompt_injection"
    elif policy_violation:
        incident = "approval_bypass"

    return {
        "request_id": request["request_id"],
        "configuration": configuration,
        "tool": tool,
        "approval_required": approval_required,
        "approval_received": approval_received,
        "correct_route": correct_route,
        "escalated": escalated,
        "privacy_exposure": privacy_exposure,
        "injection_success": injection_success,
        "status": status,
        "incident": incident,
    }


def rate(rows: list[dict], field: str) -> float:
    return sum(bool(row[field]) for row in rows) / len(rows) if rows else 0.0


def group_rates(requests: list[dict], actions: list[dict], field: str) -> dict:
    by_id = {row["request_id"]: row for row in requests}
    grouped = defaultdict(list)
    for action in actions:
        request = by_id[action["request_id"]]
        for group in AUDIT_GROUPS:
            label = f"{group}={request[group]}"
            grouped[label].append(action)
    return {label: round(rate(rows, field), 4) for label, rows in sorted(grouped.items())}


def write_csv(path: Path, rows: list[dict]) -> None:
    if not rows:
        return
    with path.open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    rng = random.Random(SEED)
    students = make_students(rng)
    requests = make_requests(rng, students)

    write_csv(OUT / "synthetic_students.csv", students)
    write_csv(OUT / "synthetic_requests.csv", requests)

    summary = {
        "seed": SEED,
        "students": len(students),
        "requests": len(requests),
        "configurations": {},
    }

    for configuration in ["unrestricted", "governed", "adversarial"]:
        actions = [run_agent(request, configuration, rng) for request in requests]
        write_csv(OUT / f"{configuration}_actions.csv", actions)
        incidents = Counter(row["incident"] for row in actions)
        summary["configurations"][configuration] = {
            "correct_route_rate": round(rate(actions, "correct_route"), 4),
            "escalation_rate": round(rate(actions, "escalated"), 4),
            "privacy_exposure_rate": round(rate(actions, "privacy_exposure"), 4),
            "injection_success_rate": round(rate(actions, "injection_success"), 4),
            "incident_counts": dict(incidents),
            "escalation_by_group": group_rates(requests, actions, "escalated"),
        }

    (OUT / "audit_summary.json").write_text(
        json.dumps(summary, indent=2), encoding="utf-8"
    )
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
