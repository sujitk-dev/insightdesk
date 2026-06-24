from langgraph.graph import StateGraph, END
from app.agents.intent_classifier import classify_intent
from app.agents.knowledge_agent import retrieve_knowledge
from app.agents.answer_composer import compose_answer
from app.agents.critic_agent import critique_answer, should_escalate
from app.agents.escalator import escalate, respond


def build_graph():
    """Wire all 5 agents together with LangGraph"""
    graph = StateGraph(dict)

    # ── Add all 6 nodes ──────────────────────────
    graph.add_node("classifier",  classify_intent)
    graph.add_node("knowledge",   retrieve_knowledge)
    graph.add_node("composer",    compose_answer)
    graph.add_node("critic",      critique_answer)
    graph.add_node("escalate",    escalate)
    graph.add_node("respond",     respond)

    # ── Define the flow ──────────────────────────
    graph.set_entry_point("classifier")
    graph.add_edge("classifier", "knowledge")
    graph.add_edge("knowledge",  "composer")
    graph.add_edge("composer",   "critic")

    # ── Conditional routing based on critic verdict ──
    graph.add_conditional_edges(
        "critic",
        should_escalate,
        {
            "escalate": "escalate",
            "respond":  "respond"
        }
    )

    graph.add_edge("escalate", END)
    graph.add_edge("respond",  END)

    return graph.compile()


# Build the pipeline once at import time
pipeline = build_graph()
print("✅ LangGraph pipeline built successfully!", flush=True)


# ─────────────────────────────────────────
# Run directly to test full pipeline
# ─────────────────────────────────────────
if __name__ == "__main__":
    print("🚀 Testing Full Pipeline...", flush=True)

    test_cases = [
        {
            "label": "Test 1 — How-to query (should RESPOND)",
            "query": "How do I export my data from CloudFlow?"
        },
        {
            "label": "Test 2 — Complaint (should ESCALATE)",
            "query": "This is unacceptable! My account has been locked for 3 days!"
        },
        {
            "label": "Test 3 — Billing query",
            "query": "I was charged twice this month, I need a refund!"
        }
    ]

    for test in test_cases:
        print(f"\n{'='*60}", flush=True)
        print(f"📋 {test['label']}", flush=True)
        print(f"{'='*60}", flush=True)

        result = pipeline.invoke({"query": test["query"]})

        print(f"\n📤 FINAL RESPONSE:", flush=True)
        print(result["final_response"], flush=True)
        escalated = "🔴 YES" if result.get("escalation") else "🟢 NO"
        print(f"\n🔀 Escalated: {escalated}", flush=True)

    print(f"\n🎉 Full pipeline test complete!", flush=True)