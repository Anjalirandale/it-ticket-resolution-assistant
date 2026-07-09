import ollama
import json
from embed_kb import embed_knowledge_base, find_similar
from classifier import classify_ticket
from logger import log_result

MODEL = "qwen2.5:1.5b"
CONFIDENCE_THRESHOLD = 0.55  # tune this based on testing

DRAFT_PROMPT = """You are an IT support assistant. Use ONLY the context below to draft a resolution for the ticket.
Be concise and actionable. If the context doesn't fully solve the issue, say what additional info is needed.

Context:
{context}

Ticket: {ticket}

Draft a resolution based on the context above.
"""

def format_context(matches):
    return "\n\n".join([f"- Issue: {m['issue']}\n  Resolution: {m['resolution']}" for m in matches])

def draft_resolution(ticket: str, matches: list) -> str:
    context = format_context(matches)
    prompt = DRAFT_PROMPT.format(context=context, ticket=ticket)

    response = ollama.chat(
        model=MODEL,
        messages=[{"role": "user", "content": prompt}],
        options={"temperature": 0.3}
    )
    return response["message"]["content"].strip()

def escalate_to_human(ticket: str, reason: str) -> dict:
    return {
        "action": "escalated",
        "ticket": ticket,
        "reason": reason
    }

def process_ticket(ticket: str, kb_embeddings):
    print(f"\n{'='*60}")
    print(f"TICKET: {ticket}")
    print(f"{'='*60}")

    # Step 1: Classify
    classification = classify_ticket(ticket)
    print(f"\n[Classification] {classification}")

    # Step 2: Retrieve
    matches = find_similar(ticket, kb_embeddings, top_k=3)
    print(f"\n[Retrieved matches]")
    for m in matches:
        print(f"  Score: {m['score']} | {m['issue']}")

    top_score = matches[0]['score'] if matches else 0

    # Step 3: Agent decision (with logging)
    if top_score >= CONFIDENCE_THRESHOLD:
        print(f"\n[Decision] Confidence {top_score} >= {CONFIDENCE_THRESHOLD} → DRAFT")
        resolution = draft_resolution(ticket, matches[:2])
        print(f"\n[Drafted Resolution]\n{resolution}")
        log_result(ticket, classification, matches, "drafted", resolution)
        return {"action": "drafted", "classification": classification, "resolution": resolution}
    else:
        reason = f"No confident match found (best score: {top_score}, threshold: {CONFIDENCE_THRESHOLD})"
        print(f"\n[Decision] Confidence {top_score} < {CONFIDENCE_THRESHOLD} → ESCALATE")
        result = escalate_to_human(ticket, reason)
        print(f"\n[Escalated] {result}")
        log_result(ticket, classification, matches, "escalated", reason)
        return result


if __name__ == "__main__":
    kb_embeddings = embed_knowledge_base()

    test_tickets = [
        "VPN keeps disconnecting every few minutes",
        "My computer is really laggy today",
        "Someone else logged into my account",
        "The office coffee machine is broken",  # deliberately irrelevant — should escalate
    ]

    for ticket in test_tickets:
        process_ticket(ticket, kb_embeddings)