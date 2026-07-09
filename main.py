from embed_kb import embed_knowledge_base
from agent import process_ticket

def main():
    print("=" * 60)
    print("IT Ticket Resolution Assistant")
    print("=" * 60)
    print("Type a ticket description and press Enter.")
    print("Type 'quit' to exit.\n")

    print("Loading knowledge base and embeddings...")
    kb_embeddings = embed_knowledge_base()
    print("Ready.\n")

    while True:
        ticket = input("Enter ticket: ").strip()
        if ticket.lower() in ("quit", "exit"):
            print("Goodbye.")
            break
        if not ticket:
            continue

        process_ticket(ticket, kb_embeddings)
        print("\n" + "-" * 60 + "\n")

if __name__ == "__main__":
    main()