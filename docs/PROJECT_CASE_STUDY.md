# Portfolio case study: Collaborative enterprise AI engineering

## Context

Two collaborative team projects provided experience with enterprise-style AI systems:

1. [KnowledgeOps AI](https://github.com/Indsafri-AI-Engineering/knowledgeops-ai) — an enterprise knowledge and operations platform involving document ingestion, access controls, identity, and AI retrieval workflows.
2. [AI Support Ticket Triage Agent](https://github.com/Group-D-AI-Interns/AI-Support-Ticket-Triage-Agent) — a ticket-triage platform with SLA and document workflows and AI-assisted analysis.

Both projects were group efforts. All ownership and code stay with the original organisations. This document describes general public architecture themes and educational takeaways; it does not claim individual authorship for team deliverables.

## KnowledgeOps architecture themes

- A browser client initiates sign-in through an identity provider.
- A backend verifies identity and checks user capabilities before processing requests.
- Authorized document content can supply context to retrieval and response generation.
- Permissions, moderation and response checks are distinct responsibilities.

## Ticket triage architecture themes

- Support tickets have structured metadata, status and ownership.
- An orchestration step can route tickets for categorisation, summarisation and review.
- Approvals, SLA evaluation and visibility constraints should be explicit.
- Human review remains important for high-impact decisions.

## My focus and learning

In the KnowledgeOps project, I studied and explained how frontend authentication, backend identity validation, capability checks and chat processing connect. The broader team worked on other components as well. For the support-triage project, this independent example illustrates workflow concepts from the team's work, without assigning exclusive individual contributions.

## Independently implemented example

I created two small, original Python workflows to illustrate these themes. The support example uses readable keyword logic, while the knowledge example applies example role filtering before token-matching. No external AI provider is called, and all example content is fictional.

## Professional reflection

These projects helped connect AI functionality with production concerns such as security, API design, human oversight and testing. The next step for an independent project is to implement real identity verification, LangGraph orchestration and retrieval evaluation with appropriate access controls.
