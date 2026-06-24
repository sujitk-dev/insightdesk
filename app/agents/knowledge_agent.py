import chromadb
from sentence_transformers import SentenceTransformer
from app.schemas import RetrievedContext

CHROMA_PATH = "./chroma_db"

client = chromadb.PersistentClient(path=CHROMA_PATH)
collection = client.get_collection("insightdesk")
model = SentenceTransformer("all-MiniLM-L6-v2")


def retrieve_knowledge(state: dict) -> dict:
    query = state["query"]
    print(f"\n🤖 Agent 2 — Knowledge Agent running...", flush=True)
    print(f"   Searching for: {query}", flush=True)

    # Convert query to embedding and search ChromaDB
    embedding = model.encode(query).tolist()
    results = collection.query(
        query_embeddings=[embedding],
        n_results=3
    )

    docs = results["documents"][0]
    metadatas = results["metadatas"][0]
    sources = [m["source"] for m in metadatas]

    # Validate with Pydantic
    context = RetrievedContext(
        documents=docs,
        sources=sources
    )
    state["context"] = context.model_dump()

    print(f"   ✅ Found {len(docs)} relevant documents", flush=True)
    for source in sources:
        print(f"      📄 {source}", flush=True)

    return state


# ─────────────────────────────────────────
# Run directly to test this agent
# ─────────────────────────────────────────
if __name__ == "__main__":
    print("🚀 Testing Knowledge Agent...", flush=True)

    test_queries = [
        "How do I export my data?",
        "My API key is not working after v2.3 update!",
        "I was charged twice this month, I need a refund!",
        "This is unacceptable! My account has been locked for 3 days!"
    ]

    for query in test_queries:
        print(f"\n{'='*50}", flush=True)
        state = {"query": query}
        result = retrieve_knowledge(state)
        print(f"   📄 Sources: {result['context']['sources']}", flush=True)
        print(f"   📝 Preview: {result['context']['documents'][0][:150]}...", flush=True)