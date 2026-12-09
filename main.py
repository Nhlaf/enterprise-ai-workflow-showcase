"""Run: python main.py --demo ticket  OR  python main.py --demo knowledge"""
import argparse
import json
from src.workflows import answer_document_question, triage_ticket


def main() -> None:
    parser = argparse.ArgumentParser(description="Original educational AI workflow patterns demo")
    parser.add_argument("--demo", choices=["ticket", "knowledge"], required=True)
    parser.add_argument("--subject", default="Suspicious login")
    parser.add_argument("--description", default="A user reports a suspicious login from a new location")
    parser.add_argument("--question", default="How do I reset my password?")
    parser.add_argument("--role", default="employee", choices=["employee", "it", "hr", "admin"])
    args = parser.parse_args()
    result = (triage_ticket(args.subject, args.description) if args.demo == "ticket" else
              answer_document_question(args.question, args.role))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
