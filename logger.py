import csv
import os
from datetime import datetime

LOG_FILE = "evaluation_log.csv"

FIELDNAMES = [
    "timestamp",
    "ticket",
    "category",
    "priority",
    "team",
    "top_match_issue",
    "top_match_score",
    "decision",
    "reason_or_resolution_snippet",
]

def init_log():
    """Create the CSV with headers if it doesn't exist yet."""
    if not os.path.exists(LOG_FILE):
        with open(LOG_FILE, "w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
            writer.writeheader()

def log_result(ticket, classification, matches, decision, detail):
    init_log()

    top_match = matches[0] if matches else {}
    row = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "ticket": ticket,
        "category": classification.get("category") if classification else "",
        "priority": classification.get("priority") if classification else "",
        "team": classification.get("team") if classification else "",
        "top_match_issue": top_match.get("issue", ""),
        "top_match_score": top_match.get("score", ""),
        "decision": decision,
        "reason_or_resolution_snippet": (detail[:150] + "...") if detail and len(detail) > 150 else detail,
    }

    with open(LOG_FILE, "a", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writerow(row)