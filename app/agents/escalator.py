from app.schemas import EscalationBundle


def escalate(state: dict) -> dict:
    """Packages everything into a bundle for human agent"""
    print(f"\n🤖 Agent 5 — Escalator running...", flush=True)
    print(f"   Preparing escalation bundle...", flush=True)

    bundle = EscalationBundle(
        customer_query=state["query"],
        intent=state["intent"]["intent"],
        retrieved_context=state["context"]["documents"],
        attempted_answer=state["answer"]["answer"],
        escalation_reason=state["verdict"]["reason"]
    )

    state["escalation"] = bundle.model_dump()
    state["final_response"] = (
        f"🔴 ESCALATED TO HUMAN AGENT\n"
        f"Reason: {bundle.escalation_reason}\n\n"
        f"A human agent will contact you shortly. "
        f"Your case has been logged with full context."
    )

    print(f"   ✅ Escalation bundle created!", flush=True)
    print(f"   📋 Reason: {bundle.escalation_reason}", flush=True)
    return state


def respond(state: dict) -> dict:
    """Sends the final answer to the customer"""
    print(f"\n🤖 Agent 5 — Responder running...", flush=True)
    print(f"   Preparing final response...", flush=True)

    answer = state["answer"]["answer"]
    citations = state["answer"]["citations"]
    confidence = state["answer"]["confidence"]

    state["final_response"] = (
        f"✅ {answer}\n\n"
        f"📚 Sources: {', '.join(citations)}\n"
        f"🎯 Confidence: {int(confidence * 100)}%"
    )

    print(f"   ✅ Response ready!", flush=True)
    print(f"   💬 {answer[:80]}...", flush=True)
    return state


# ─────────────────────────────────────────
# Run directly to test this agent
# ─────────────────────────────────────────
if __name__ == "__main__":
    print("🚀 Testing Escalator Agent...", flush=True)

    # Test 1 — Normal response
    print(f"\n{'='*50}", flush=True)
    print("Test 1 — Normal RESPOND path", flush=True)
    state1 = {
        "query": "How do I export my data?",
        "intent": {"intent": "how_to", "urgency": "low"},
        "context": {"documents": ["Export guide..."], "sources": ["export_data.md"]},
        "answer": {
            "answer": "Go to Dashboard > Workflows > Export and choose CSV or JSON.",
            "citations": ["export_data.md"],
            "confidence": 0.9
        },
        "verdict": {
            "should_escalate": False,
            "reason": "Answer is clear and accurate",
            "revised_answer": None
        }
    }
    result1 = respond(state1)
    print(f"\n📤 Final Response:", flush=True)
    print(result1["final_response"], flush=True)

    # Test 2 — Escalation path
    print(f"\n{'='*50}", flush=True)
    print("Test 2 — ESCALATE path", flush=True)
    state2 = {
        "query": "This is unacceptable! My account locked for 3 days!",
        "intent": {"intent": "complaint", "urgency": "high"},
        "context": {"documents": ["Account help..."], "sources": ["TKT-011"]},
        "answer": {
            "answer": "Please try resetting your password.",
            "citations": ["reset_password.md"],
            "confidence": 0.5
        },
        "verdict": {
            "should_escalate": True,
            "reason": "Customer complaint requires human agent attention",
            "revised_answer": None
        }
    }
    result2 = escalate(state2)
    print(f"\n📤 Final Response:", flush=True)
    print(result2["final_response"], flush=True)