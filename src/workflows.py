"""Independent, deterministic demonstrations of enterprise AI workflow patterns.

No company code, data, LLM calls, or proprietary integration is included.
These rules are illustrative and do not represent production AI predictions.
"""

from dataclasses import asdict, dataclass
from typing import Literal
import re


Priority = Literal["low", "medium", "high"]


@dataclass(frozen=True)
class TicketAssessment:
    category: str
    priority: Priority
    summary: str
    requires_human_review: bool
    rationale: str


def triage_ticket(subject: str, description: str) -> dict:
    """Classify a fictional support ticket using transparent example rules."""
    if not subject.strip() or not description.strip():
        raise ValueError("Both subject and description are required")
    text = f"{subject} {description}".lower()
    keywords = {
        "security": ["phishing", "compromised", "breach", "suspicious login"],
        "access": ["password", "sign in", "login", "permission", "locked out"],
        "payments": ["invoice", "payment", "billing", "refund"],
        "technical": ["error", "crash", "bug", "not working"],
    }
    category = next((name for name, terms in keywords.items() if any(t in text for t in terms)), "general")
    high = ["breach", "compromised", "production down", "urgent", "phishing", "suspicious login"]
    medium = ["blocked", "locked out", "error", "not working", "payment"]
    priority: Priority = "high" if any(term in text for term in high) else (
        "medium" if any(term in text for term in medium) else "low"
    )
    requires_review = priority == "high"
    return asdict(TicketAssessment(
        category=category,
        priority=priority,
        summary=f"{subject.strip()}: {description.strip()[:120]}",
        requires_human_review=requires_review,
        rationale="Demonstration keyword rules; a human must verify consequential classifications.",
    ))


@dataclass(frozen=True)
class DemoDocument:
    title: str
    allowed_roles: tuple[str, ...]
    text: str


DOCUMENTS = (
    DemoDocument("Password Guidance", ("employee", "it", "admin"),
                 "To reset your password, use the fictional self-service portal and follow verification steps."),
    DemoDocument("IT Incident Guide", ("it", "admin"),
                 "IT responders record incidents, assess severity, and escalate critical security events."),
    DemoDocument("Sample HR Leave Guide", ("hr", "admin"),
                 "Leave requests in this fictional organisation require manager review."),
)


def answer_document_question(question: str, role: str) -> dict:
    """Retrieve only fictional documents permitted for a given example role.

    A token overlap retrieval example, not an actual LLM or authentication service.
    """
    if not question.strip():
        raise ValueError("Question is required")
    if role not in {"employee", "it", "hr", "admin"}:
        raise ValueError("Unknown example role")
    words = set(re.findall(r"[a-z]{3,}", question.lower()))
    visible = [d for d in DOCUMENTS if role in d.allowed_roles]
    scored = []
    for doc in visible:
        tokens = set(re.findall(r"[a-z]{3,}", f"{doc.title} {doc.text}".lower()))
        score = len(words & tokens)
        if score:
            scored.append((score, doc))
    if not scored:
        return {"answer": "No relevant permitted document found.", "sources": [], "role": role}
    scored.sort(key=lambda item: (-item[0], item[1].title))
    best = scored[0][1]
    return {"answer": best.text, "sources": [best.title], "role": role}
