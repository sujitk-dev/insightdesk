import os
import json
import chromadb
from sentence_transformers import SentenceTransformer

DATA_DIR = "./data"
CHROMA_PATH = "./chroma_db"

print("🔧 Connecting to ChromaDB...")
client = chromadb.PersistentClient(path=CHROMA_PATH)
collection = client.get_or_create_collection("insightdesk")

print("🔧 Loading embedding model...")
model = SentenceTransformer("all-MiniLM-L6-v2")


def ingest_articles():
    articles_dir = os.path.join(DATA_DIR, "articles")
    files = [f for f in os.listdir(articles_dir) if f.endswith(".md")]

    if not files:
        print("⚠️  No articles found in data/articles/")
        return

    print(f"\n📄 Ingesting {len(files)} articles...")
    for filename in files:
        path = os.path.join(articles_dir, filename)
        with open(path, "r", encoding="utf-8") as f:
            text = f.read()

        embedding = model.encode(text).tolist()

        # Use upsert to avoid duplicate errors
        collection.upsert(
            documents=[text],
            embeddings=[embedding],
            ids=[filename],
            metadatas=[{"source": filename, "type": "article"}]
        )
        print(f"   ✅ Ingested: {filename}")


def ingest_tickets():
    tickets_path = os.path.join(DATA_DIR, "tickets", "tickets.json")

    if not os.path.exists(tickets_path):
        print("⚠️  No tickets.json found in data/tickets/")
        return

    with open(tickets_path, "r", encoding="utf-8") as f:
        tickets = json.load(f)

    print(f"\n🎫 Ingesting {len(tickets)} tickets...")
    for ticket in tickets:
        text = f"Q: {ticket['customer_question']}\nA: {ticket['resolution']}"
        embedding = model.encode(text).tolist()

        collection.upsert(
            documents=[text],
            embeddings=[embedding],
            ids=[ticket["id"]],
            metadatas=[{
                "source": ticket["id"],
                "type": "ticket",
                "intent": ticket["intent"]
            }]
        )
        print(f"   ✅ Ingested: {ticket['id']}")


if __name__ == "__main__":
    print("🚀 Starting RAG data ingestion...")
    ingest_articles()
    ingest_tickets()
    print("\n🎉 All data ingested into ChromaDB!")
    print(f"📦 Total documents: {collection.count()}")