# IT Ticket Resolution Assistant

A small end-to-end system that classifies incoming IT support tickets, retrieves relevant
past resolutions using semantic search (RAG), and makes an agentic decision to either draft
a resolution or escalate to a human — depending on retrieval confidence.

Built as a learning project to practically understand three core GenAI concepts: structured
LLM prompting, retrieval-augmented generation, and agentic decision-making — in the context
of an ITSM/AIOps-style use case. Runs entirely locally, no API keys or paid services required.

## Architecture

```
Ticket text
    │
    ▼
[1] Classification (LLM, structured JSON output)
    → category, priority, team
    │
    ▼
[2] Retrieval (embeddings + cosine similarity)
    → top-k most similar past resolutions from a 50-entry mock knowledge base
    │
    ▼
[3] Agent decision (confidence threshold on top retrieval score)
    → if confident enough: draft a resolution grounded in retrieved context
    → if not confident enough: escalate to a human with a reason
    │
    ▼
Logged to evaluation_log.csv
```

## Components

| File | Purpose |
|---|---|
| `knowledge_base.py` | 50 mock IT issue/resolution pairs across Network, Hardware, Software, Access/Security, Email, and Misc categories |
| `classifier.py` | Classifies a raw ticket into category/priority/team using structured prompting |
| `embed_kb.py` | Embeds the knowledge base and performs cosine-similarity retrieval |
| `agent.py` | Orchestrates classify → retrieve → decide → draft/escalate |
| `logger.py` | Appends every processed ticket + decision to `evaluation_log.csv` |
| `main.py` | Interactive CLI entry point |

## Models used

- **Generation**: `qwen2.5:1.5b` via [Ollama](https://ollama.com) — runs fully locally on CPU, no API key needed
- **Embeddings**: `all-MiniLM-L6-v2` via `sentence-transformers` — also fully local

## Key design decisions

**Why a confidence threshold instead of always drafting a response?**
The main risk in a RAG system isn't retrieving nothing — it's confidently generating a
plausible-sounding but wrong answer when the knowledge base doesn't actually have a good
match. The threshold on the top retrieval score is a simple guardrail against that: below
threshold, the system escalates rather than guesses.

**Why 0.55 as the threshold?**
Chosen empirically by testing a mix of close matches, semantically-similar-but-differently-worded
tickets, and clearly out-of-scope tickets, then picking a cutoff that separated "genuinely
related" from "not related" in that test set. This is a known limitation — a single global
threshold is a blunt instrument. A case like "my computer is really laggy today" scored 0.426
against "Laptop running very slow" (0.399) — clearly the right answer conceptually, but just
under threshold with this embedding model. In a production system, this would likely be
addressed with a better/larger embedding model, or a secondary LLM-based relevance check rather
than a single fixed number.

**Why classify AND retrieve, rather than just retrieve?**
Classification (category/priority/team) is useful independently of resolution — e.g., for
routing or reporting — even when the system escalates and doesn't draft a resolution at all.
It also demonstrates structured output as a distinct skill from semantic retrieval.

**Why a small local model (1.5B parameters) instead of a larger one?**
Chosen deliberately to run on modest hardware (CPU-only, no GPU) with zero cost. With tight
prompting (explicit JSON schema, low temperature, few-shot examples), even a small model
performs reliably for structured classification. The tradeoff shows up more in free-text
generation (the drafted resolutions), where the model is noticeably more verbose than a larger
model would likely be — a concrete example of the model-size-vs-quality tradeoff in practice.

## Example run

```
TICKET: VPN keeps disconnecting every few minutes
[Classification] {'category': 'Network', 'priority': 'High', 'team': 'Infra'}
[Retrieved matches]
  Score: 0.745 | VPN disconnects intermittently
  Score: 0.477 | VPN authentication failure
[Decision] Confidence 0.745 >= 0.55 → DRAFT
[Drafted Resolution]
1. Check for unstable Wi-Fi signal or switch to a wired connection.
2. Update VPN client to latest version (known bug in versions before 4.2).
3. Reset VPN credentials via the identity portal if the issue persists.
...
```

```
TICKET: The office coffee machine is broken
[Classification] {'category': 'Hardware', 'priority': 'Low', 'team': 'Desktop Support'}
[Retrieved matches]
  Score: 0.388 | Printer paper jam
  Score: 0.252 | Laptop won't turn on
[Decision] Confidence 0.388 < 0.55 → ESCALATE
[Escalated] {'reason': 'No confident match found (best score: 0.388, threshold: 0.55)'}
```
The second example is a deliberate out-of-scope test — the system correctly declines to
fabricate an IT-style resolution for something outside its knowledge base, rather than
hallucinating one.

## Known limitations / what a production version would need

- Mock knowledge base (50 entries) — real deployment would need a much larger, continuously
  updated KB, likely backed by a proper vector database (Chroma/Pinecone/pgvector) instead of
  in-memory cosine similarity
- Single global confidence threshold — a per-category threshold, or an LLM-based relevance
  judgment step, would likely perform better
- No conversation memory / multi-turn handling — each ticket is processed independently
- No authentication, audit logging beyond the CSV, or integration with a real ticketing system
- Evaluation is currently manual (reading `evaluation_log.csv`) rather than using formal RAG
  evaluation metrics (e.g., retrieval precision/recall, faithfulness scoring)
- Runs on a small local model for cost/hardware reasons — a larger model (local or cloud) would
  likely produce more concise, higher-quality drafted resolutions

## How to run

```bash
pip install -r requirements.txt
ollama pull qwen2.5:1.5b
python main.py
```