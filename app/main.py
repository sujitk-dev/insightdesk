from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
from app.agents.orchestrator import pipeline
from app.tools.lookup_account import lookup_account_status
from app.tools.check_ticket import check_existing_ticket
from app.tools.get_billing_info import get_billing_info

# ── FastAPI App ───────────────────────────
app = FastAPI(
    title="InsightDesk API",
    description="AI-powered customer support with safe escalation",
    version="1.0.0"
)


# ── Request & Response Models ─────────────
class QueryRequest(BaseModel):
    query: str
    user_id: Optional[str] = "anonymous"


class QueryResponse(BaseModel):
    query: str
    intent: Optional[str] = None
    urgency: Optional[str] = None
    final_response: str
    escalated: bool
    sources: Optional[list] = []
    confidence: Optional[float] = None


# ── Endpoints ─────────────────────────────

@app.get("/health")
def health():
    """Health check endpoint"""
    return {
        "status": "ok",
        "service": "InsightDesk",
        "version": "1.0.0"
    }


@app.post("/process", response_model=QueryResponse)
def process_query(request: QueryRequest):
    """
    Main endpoint — processes customer query through all 5 agents
    """
    try:
        print(f"\n📥 New query from {request.user_id}: {request.query}", flush=True)

        # Run through LangGraph pipeline
        result = pipeline.invoke({"query": request.query})

        # Build response
        escalated = result.get("escalation") is not None
        intent_data = result.get("intent") or {}
        answer_data = result.get("answer") or {}

        # Clean up enum display (remove "IntentType." and "UrgencyLevel." prefix)
        intent_val = str(intent_data.get("intent", "unknown"))
        urgency_val = str(intent_data.get("urgency", "low"))
        intent_val = intent_val.split(".")[-1] if "." in intent_val else intent_val
        urgency_val = urgency_val.split(".")[-1] if "." in urgency_val else urgency_val

        return QueryResponse(
            query=request.query,
            intent=intent_val,
            urgency=urgency_val,
            final_response=result.get("final_response", "No response generated"),
            escalated=escalated,
            sources=answer_data.get("citations", []),
            confidence=answer_data.get("confidence", None)
        )

    except Exception as e:
        print(f"❌ Error: {e}", flush=True)
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/tickets/{ticket_id}")
def get_ticket(ticket_id: str):
    """Get status of a specific support ticket"""
    return check_existing_ticket(ticket_id)


@app.get("/accounts/{user_id}")
def get_account(user_id: str):
    """Get account status for a user"""
    return lookup_account_status(user_id)


@app.get("/billing/{user_id}")
def get_billing(user_id: str):
    """Get billing information for a user"""
    return get_billing_info(user_id)