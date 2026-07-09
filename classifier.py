import ollama
import json

MODEL = "qwen2.5:1.5b"

SYSTEM_PROMPT = """You are an IT ticket triage assistant for an enterprise helpdesk.
Classify the ticket into exactly one category, one priority, and one team.

Respond with ONLY valid JSON, no explanation, no markdown formatting, no extra text:
{"category": "Network|Hardware|Software|Access|Other", "priority": "High|Medium|Low", "team": "Infra|Desktop Support|Security|App Support"}
"""

def classify_ticket(ticket_text: str) -> dict:
    response = ollama.chat(
        model=MODEL,
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": ticket_text}
        ],
        options={"temperature": 0}  # deterministic, we want consistency
    )

    raw_output = response["message"]["content"].strip()

    # small models sometimes wrap JSON in markdown fences despite instructions — strip if present
    if raw_output.startswith("```"):
        raw_output = raw_output.strip("`").replace("json", "", 1).strip()

    try:
        parsed = json.loads(raw_output)
        return parsed
    except json.JSONDecodeError:
        print(f"⚠️ Model didn't return valid JSON. Raw output was:\n{raw_output}")
        return None


if __name__ == "__main__":
    test_tickets = [
        "VPN keeps disconnecting every 10 minutes",
        "Need Photoshop installed on my laptop",
        "Printer on 3rd floor is jammed",
        "I forgot my password and I'm locked out of my account",
    ]

    for ticket in test_tickets:
        print(f"\nTicket: {ticket}")
        result = classify_ticket(ticket)
        print(f"Result: {result}")