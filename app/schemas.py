from pydantic import BaseModel
from typing import Optional, List
from enum import Enum


class IntentType(str, Enum):
    how_to = "how_to"
    bug = "bug"
    billing = "billing"
    complaint = "complaint"


class UrgencyLevel(str, Enum):
    low = "low"
    medium = "medium"
    high = "high"


# Agent 1 output — what the classifier returns
class ClassifiedIntent(BaseModel):
    intent: IntentType
    urgency: UrgencyLevel
    summary: str


# Agent 2 output — what RAG retrieves
class RetrievedContext(BaseModel):
    documents: List[str]
    sources: List[str]


# Agent 3 output — the composed answer
class ComposedAnswer(BaseModel):
    answer: str
    citations: List[str]
    confidence: float  # 0.0 to 1.0


# Agent 4 output — critic's verdict
class CriticVerdict(BaseModel):
    should_escalate: bool
    reason: str
    revised_answer: Optional[str] = None


# Agent 5 output — escalation bundle for human agent
class EscalationBundle(BaseModel):
    customer_query: str
    intent: str
    retrieved_context: List[str]
    attempted_answer: str
    escalation_reason: str


# Main shared state — passed between ALL agents in LangGraph
class AgentState(BaseModel):
    query: str
    intent: Optional[dict] = None
    context: Optional[dict] = None
    answer: Optional[dict] = None
    verdict: Optional[dict] = None
    escalation: Optional[dict] = None
    final_response: Optional[str] = None