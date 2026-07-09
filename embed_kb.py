from sentence_transformers import SentenceTransformer
from knowledge_base import KNOWLEDGE_BASE
import numpy as np

embedder = SentenceTransformer('all-MiniLM-L6-v2')  # small, fast, ~80MB

def embed_knowledge_base():
    texts = [f"{item['issue']}: {item['resolution']}" for item in KNOWLEDGE_BASE]
    embeddings = embedder.encode(texts)
    return embeddings

def find_similar(query: str, embeddings, top_k=3):
    query_embedding = embedder.encode([query])[0]
    
    similarities = []
    for i, kb_embedding in enumerate(embeddings):
        cos_sim = np.dot(query_embedding, kb_embedding) / (
            np.linalg.norm(query_embedding) * np.linalg.norm(kb_embedding)
        )
        similarities.append((i, cos_sim))
    
    similarities.sort(key=lambda x: x[1], reverse=True)
    top_matches = similarities[:top_k]
    
    results = []
    for idx, score in top_matches:
        results.append({
            "issue": KNOWLEDGE_BASE[idx]["issue"],
            "resolution": KNOWLEDGE_BASE[idx]["resolution"],
            "score": round(float(score), 3)
        })
    return results

if __name__ == "__main__":
    kb_embeddings = embed_knowledge_base()
    
    test_query = "VPN keeps disconnecting every 10 minutes"
    matches = find_similar(test_query, kb_embeddings)
    
    print(f"Query: {test_query}\n")
    for m in matches:
        print(f"Score: {m['score']} | {m['issue']}")
        print(f"  → {m['resolution']}\n")