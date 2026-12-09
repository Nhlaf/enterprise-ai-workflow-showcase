import unittest
from src.workflows import answer_document_question, triage_ticket


class TicketTests(unittest.TestCase):
    def test_security_escalates(self):
        result = triage_ticket("Possible phishing", "An account was compromised")
        self.assertEqual(result["category"], "security")
        self.assertEqual(result["priority"], "high")
        self.assertTrue(result["requires_human_review"])

    def test_suspicious_login_escalates(self):
        result = triage_ticket("Suspicious login", "A new device logged in")
        self.assertEqual(result["priority"], "high")

    def test_normal_ticket(self):
        result = triage_ticket("Request", "Please provide a status update")
        self.assertEqual(result["priority"], "low")

    def test_missing_text(self):
        with self.assertRaises(ValueError):
            triage_ticket("", "hello")


class KnowledgeTests(unittest.TestCase):
    def test_employee_can_read_password_guide(self):
        result = answer_document_question("password reset guidance", "employee")
        self.assertIn("Password Guidance", result["sources"])

    def test_employee_cannot_read_hr_guide(self):
        result = answer_document_question("leave requests manager review", "employee")
        self.assertNotIn("Sample HR Leave Guide", result["sources"])

    def test_hr_can_read_hr_guide(self):
        result = answer_document_question("leave requests manager review", "hr")
        self.assertIn("Sample HR Leave Guide", result["sources"])

    def test_invalid_role(self):
        with self.assertRaises(ValueError):
            answer_document_question("password", "unknown")


if __name__ == "__main__":
    unittest.main()
