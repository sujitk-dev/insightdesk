import json
from langchain_ollama import ChatOllama
from app.schemas import CriticVerdict

llm = ChatOllama(model="llama3.2:1b")


def critique_answer(state: dict) -> dict:
    query = state["query"]
    answer = state["answer"]["answer"]
    confidence = state["answer"]["confidence"]
    intent = state["intent"]["intent"]

    print(f"\n🤖 Agent 4 — Critic Agent running...", flush=True)
    print(f"   Checking answer quality...", flush=True)
    print(f"   Confidence: {confidence} | Intent: {intent}", flush=True)

    # Auto escalate complaints and low confidence without calling LLM
    if intent == "complaint":
        print(f"   ⚠️  Complaint detected — auto escalating!", flush=True)
        state["verdict"] = {
            "should_escalate": True,
            "reason": "Customer complaint requires human agent attention",
            "revised_answer": None
        }
        return state

    if confidence < 0.6:
        print(f"   ⚠️  Low confidence ({confidence}) — auto escalating!", flush=True)
        state["verdict"] = {
            "should_escalate": True,
            "reason": f"Low confidence score ({confidence}) — not enough information found",
            "revised_answer": None
        }
        return state

    # For good answers, ask LLM to verify
    prompt = f"""You are a quality control critic for customer support answers.

Review this answer and decide if it should be sent to the customer or escalated to a human.

Customer Question: "{query}"
AI Answer: "{answer}"
Confidence Score: {confidence}
Intent Type: {intent}

Respond with ONLY a JSON object:
{{
    "should_escalate": false,
    "reason": "answer is clear and accurate",
    "revised_answer": null
}}

Escalate (should_escalate: true) if:
- Answer is vague or unhelpful
- Answer contains made-up information
- Question needs account access to solve

Do NOT escalate if:
- Answer clearly addresses the question
- Answer has specific steps
- Confidence is above 0.7

Return ONLY the JSON, no extra text."""

    response = llm.invoke(prompt)
    raw = response.content.strip()

    # Clean markdown
    if "```json" in raw:
        raw = raw.split("```json")[1].split("```")[0].strip()
    elif "```" in raw:
        raw = raw.split("```")[1].split("```")[0].strip()

    start = raw.find("{")
    end = raw.rfind("}") + 1
    if start != -1 and end > start:
        raw = raw[start:end]

    try:
        data = json.loads(raw)
        verdict = CriticVerdict(
            should_escalate=bool(data.get("should_escalate", False)),
            reason=data.get("reason", "Answer looks good"),
            revised_answer=data.get("revised_answer", None)
        )
        state["verdict"] = verdict.model_dump()
        status = "🔴 ESCALATE" if verdict.should_escalate else "🟢 RESPOND"
        print(f"   ✅ Verdict: {status}", flush=True)
        print(f"   📝 Reason: {verdict.reason}", flush=True)

    except Exception as e:
        print(f"   ⚠️  Parse error: {e} — defaulting to respond", flush=True)
        state["verdict"] = {
            "should_escalate": False,
            "reason": "Answer appears satisfactory",
            "revised_answer": None
        }

    return state


def should_escalate(state: dict) -> str:
    """LangGraph routing function"""
    if state["verdict"]["should_escalate"]:
        return "escalate"
    return "respond"


# ─────────────────────────────────────────
# Run directly to test this agent
# ─────────────────────────────────────────
if __name__ == "__main__":
    print("🚀 Testing Critic Agent...", flush=True)

    # Test 1 — Good answer (should RESPOND)
    print(f"\n{'='*50}", flush=True)
    print("Test 1 — Good answer (should RESPOND)", flush=True)
    state1 = {
        "query": "How do I export my data?",
        "intent": {"intent": "how_to", "urgency": "low"},
        "answer": {
            "answer": "Go to Dashboard > Workflows > Export. Choose CSV or JSON and click Download.",
            "citations": ["export_data.md"],
            "confidence": 0.9
        }
    }
    result1 = critique_answer(state1)
    print(f"   🎯 Decision: {should_escalate(result1).upper()}", flush=True)

    # Test 2 — Complaint (should ESCALATE)
    print(f"\n{'='*50}", flush=True)
    print("Test 2 — Complaint (should ESCALATE)", flush=True)
    state2 = {
        "query": "This is unacceptable! My account locked for 3 days!",
        "intent": {"intent": "complaint", "urgency": "high"},
        "answer": {
            "answer": "Please try resetting your password.",
            "citations": ["reset_password.md"],
            "confidence": 0.5
        }
    }
    result2 = critique_answer(state2)
    print(f"   🎯 Decision: {should_escalate(result2).upper()}", flush=True)

    # Test 3 — Low confidence (should ESCALATE)
    print(f"\n{'='*50}", flush=True)
    print("Test 3 — Low confidence (should ESCALATE)", flush=True)
    state3 = {
        "query": "Why is my account showing wrong timezone?",
        "intent": {"intent": "bug", "urgency": "low"},
        "answer": {
            "answer": "I could not find a clear answer for this.",
            "citations": [],
            "confidence": 0.3
        }
    }
    result3 = critique_answer(state3)
    print(f"   🎯 Decision: {should_escalate(result3).upper()}", flush=True)