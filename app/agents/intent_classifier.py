import json
from langchain_ollama import ChatOllama
from app.schemas import ClassifiedIntent, IntentType, UrgencyLevel

llm = ChatOllama(model="llama3.2:1b")


def classify_intent(state: dict) -> dict:
    query = state["query"]
    print(f"\n🤖 Agent 1 — Intent Classifier running...")
    print(f"   Query: {query}")

    prompt = f"""You are a customer support intent classifier.

Classify this customer query and respond with ONLY a JSON object.
No explanation, no markdown, just the JSON.

Query: "{query}"

Return exactly this JSON format:
{{
    "intent": "how_to" or "bug" or "billing" or "complaint",
    "urgency": "low" or "medium" or "high",
    "summary": "one sentence summary of what customer wants"
}}

Rules:
- intent "how_to" = customer asking how to do something
- intent "bug" = customer reporting something broken
- intent "billing" = customer asking about payment/invoice/refund
- intent "complaint" = customer is angry or frustrated
- urgency "high" = angry customer or service is down
- urgency "medium" = billing issue or bug
- urgency "low" = general how-to question"""

    response = llm.invoke(prompt)
    raw = response.content.strip()

    # Clean response if model adds markdown
    if "```json" in raw:
        raw = raw.split("```json")[1].split("```")[0].strip()
    elif "```" in raw:
        raw = raw.split("```")[1].split("```")[0].strip()

    # Find JSON object
    start = raw.find("{")
    end = raw.rfind("}") + 1
    if start != -1 and end > start:
        raw = raw[start:end]

    try:
        data = json.loads(raw)
        # Validate with Pydantic
        # Fix: if model returns list instead of string, take first item
        intent_val = data.get("intent", "how_to")
        urgency_val = data.get("urgency", "low")
        if isinstance(intent_val, list):
            intent_val = intent_val[0] if intent_val else "how_to"
        if isinstance(urgency_val, list):
            urgency_val = urgency_val[0] if urgency_val else "low"

        # Validate with Pydantic
        intent = ClassifiedIntent(
            intent=intent_val,
            urgency=urgency_val,
            summary=data.get("summary", query)
        )
        state["intent"] = intent.model_dump()
        print(f"   ✅ Intent: {intent.intent} | Urgency: {intent.urgency}")
    except Exception as e:
        print(f"   ⚠️  Parse error: {e} — using smart defaults")
        # Smart defaults based on keywords
        query_lower = query.lower()
        if any(word in query_lower for word in ["charge", "bill", "refund", "payment", "invoice"]):
            intent_val = "billing"
            urgency_val = "medium"
        elif any(word in query_lower for word in ["broken", "error", "not working", "fail", "bug"]):
            intent_val = "bug"
            urgency_val = "medium"
        elif any(word in query_lower for word in ["unacceptable", "angry", "frustrated", "locked", "worst"]):
            intent_val = "complaint"
            urgency_val = "high"
        else:
            intent_val = "how_to"
            urgency_val = "low"

        state["intent"] = {
            "intent": intent_val,
            "urgency": urgency_val,
            "summary": query
        }
        

    return state

# ─────────────────────────────────────────
# Run directly to test this agent
# ─────────────────────────────────────────
if __name__ == "__main__":
    print("🚀 Testing Intent Classifier...", flush=True)
    
    test_queries = [
        "How do I export my data?",
        "My API key is not working after v2.3 update!",
        "I was charged twice this month, I need a refund!",
        "This is unacceptable! My account has been locked for 3 days!"
    ]
    
    for query in test_queries:
        print(f"\n{'='*50}", flush=True)
        state = {"query": query}
        result = classify_intent(state)
        print(f"   📝 Summary: {result['intent']['summary']}", flush=True)