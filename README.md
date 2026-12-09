# Enterprise AI Workflow Showcase

**An original, standalone portfolio demonstration informed by lessons learned from collaborative AI engineering work.** This is **not** a copy, fork, extract, or deployment of any organisation-owned project.

## The problem

Enterprise support systems receive varied requests and documents. Useful software needs to route tickets, identify cases needing human attention, retrieve relevant information, and ensure users only see documents they're authorised to access.

## What this demo does

1. **Support ticket triage:** categorises fictional tickets, assigns example priority levels, summarises requests, and flags high-priority cases for human review.
2. **Permission-aware document Q&A:** searches a small, fully fictional collection of internal guides and only retrieves documents permitted for an example role.

The project uses **deterministic local rules**, not an LLM. These are simplified teaching examples showing system boundaries, explainability, and testability. They do **not** constitute production authentication, an enterprise permission system, a trained classifier, or a production RAG application.

## Architecture

```mermaid
flowchart TD
  User[CLI user] --> Route{Demo chosen}
  Route --> Ticket[Ticket input validation]
  Ticket --> Category[Illustrative category and priority rules]
  Category --> Escalate{High priority?}
  Escalate -->|Yes| Review[Flag for human review]
  Escalate -->|No| Result[Ticket assessment JSON]
  Review --> Result
  Route --> Question[Question and example role]
  Question --> Permit[Filter permitted fictional documents]
  Permit --> Retrieve[Simple token-overlap matching]
  Retrieve --> Answer[Document excerpt with source]
```

## Technology

Python 3.10+ standard library, dataclasses, unittest, GitHub Actions. No API keys, cloud services, paid tools, or external dependencies required.

## Run locally

```bash
python main.py --demo ticket
python main.py --demo ticket --subject "Payment error" --description "Checkout is not working"
python main.py --demo knowledge
python main.py --demo knowledge --role hr --question "How are leave requests reviewed?"
python -m unittest discover -s tests -v
```

## Example outcomes

- A ticket mentioning a suspicious login is categorised as **security**, prioritised **high**, and marked for human review.
- An employee-role query can retrieve the fictional password guide, but cannot access the fictional HR-only leave guide.
- Tests cover classification, validation, permitted retrieval, and role isolation.

## Connection to collaborative learning

The architecture and learning goals were informed by participation in collaborative work on:

- [KnowledgeOps AI — Indsafri AI Engineering](https://github.com/Indsafri-AI-Engineering/knowledgeops-ai), which explored enterprise knowledge workflows, RAG, authentication and authorisation.
- [AI Support Ticket Triage Agent — Group D AI Interns](https://github.com/Group-D-AI-Interns/AI-Support-Ticket-Triage-Agent), a team-built support workflow and AI triage system.

**Credits:** Both original repositories belong to their respective organisations and teams. This educational demo was independently written for personal portfolio use. It does not reproduce, claim ownership of, or substitute for the teams' work.

## What I learned and would build next

- **Workflow design:** Separate validation, decision rules, data retrieval and response generation.
- **Safety and access control:** Filter knowledge by permission before selecting response context; enforce real permissions in a trusted backend for production.
- **Human oversight:** Consequential cases require review rather than automatic decisions.
- **Quality:** Unit tests make routing and access constraints observable.

Next improvements could include a web UI, authenticated FastAPI endpoints, a real vector store and LLM evaluation. Those features are **not implemented** in this version.

## Repository structure

```text
src/workflows.py           # Original illustrative workflow logic
main.py                    # CLI demo
tests/test_workflows.py    # Unit tests
docs/PROJECT_CASE_STUDY.md # Team project learning and independent implementation
.github/workflows/tests.yml # Automated test workflow
```
