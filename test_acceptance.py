"""Acceptance tests for PDF Q&A system."""

import sys
from main import PDFQASystem
from config import GOOGLE_API_KEY


class AcceptanceTests:
    """Run acceptance tests as specified in requirements."""

    def __init__(self, pdf_path: str):
        """Initialize test suite with PDF path."""
        self.pdf_path = pdf_path
        self.qa_system = PDFQASystem(pdf_path)
        self.test_results = []

    def setup(self):
        """Setup: Ingest and index PDF."""
        print("\n" + "=" * 70)
        print("ACCEPTANCE TEST SUITE")
        print("=" * 70)
        print(f"\nSetting up: Ingesting and indexing {self.pdf_path}...")
        self.qa_system.ingest_and_index()
        print("✓ Setup complete\n")

    def run_test(self, test_name: str, question: str, expected_behavior: str):
        """
        Run a single test case.

        Args:
            test_name: Name of the test
            question: Question to ask
            expected_behavior: Description of expected behavior
        """
        print("\n" + "-" * 70)
        print(f"TEST: {test_name}")
        print("-" * 70)
        print(f"Question: {question}")
        print(f"Expected: {expected_behavior}")
        print("-" * 70)

        try:
            result = self.qa_system.ask_question(question, show_debug=True)
            self.qa_system.display_result(result)

            # Record result
            self.test_results.append(
                {
                    "test": test_name,
                    "question": question,
                    "answer": result["answer"],
                    "status": "COMPLETED",
                }
            )

        except Exception as e:
            print(f"\n❌ TEST FAILED: {e}\n")
            self.test_results.append(
                {
                    "test": test_name,
                    "question": question,
                    "error": str(e),
                    "status": "FAILED",
                }
            )

    def test_1_grounded_fact(self):
        """Test 1: Grounded fact question."""
        self.run_test(
            test_name="Test 1: Grounded Fact Question",
            question="What are the major business segments discussed in the document?",
            expected_behavior="Answer mentions segments present in the PDF and includes citations",
        )

    def test_2_numeric(self):
        """Test 2: Numeric question."""
        self.run_test(
            test_name="Test 2: Numeric Question",
            question="What is the consolidated total income in H1-26?",
            expected_behavior="Returns the correct value found in the PDF with citation(s), or 'Not found in the document.'",
        )

    def test_3_cross_section(self):
        """Test 3: Cross-section question."""
        self.run_test(
            test_name="Test 3: Cross-Section Question",
            question="What drivers are mentioned for EBITDA changes in H1-26?",
            expected_behavior="Answer must reference the document's stated drivers and cite them",
        )

    def test_4_negative_control(self):
        """Test 4: Negative control."""
        self.run_test(
            test_name="Test 4: Negative Control",
            question="What is the CEO's email address?",
            expected_behavior="'Not found in the document.'",
        )

    def test_5_conversational_followup(self):
        """Test 5: Conversational follow-up."""
        # First question
        self.run_test(
            test_name="Test 5a: Conversational Context (Q1)",
            question="Summarize airport performance in H1-26.",
            expected_behavior="Summary with citations",
        )

        # Follow-up question
        self.run_test(
            test_name="Test 5b: Conversational Follow-up (Q2)",
            question="Break that down into passenger and cargo changes.",
            expected_behavior="Q2 should be answered as a follow-up (chat history aware) and still cite the document",
        )

    def run_all_tests(self):
        """Run all acceptance tests."""
        self.setup()

        print("\n" + "=" * 70)
        print("RUNNING ACCEPTANCE TESTS")
        print("=" * 70)

        self.test_1_grounded_fact()
        self.test_2_numeric()
        self.test_3_cross_section()
        self.test_4_negative_control()
        self.test_5_conversational_followup()

        # Summary
        print("\n" + "=" * 70)
        print("TEST SUMMARY")
        print("=" * 70)

        completed = sum(1 for r in self.test_results if r["status"] == "COMPLETED")
        failed = sum(1 for r in self.test_results if r["status"] == "FAILED")

        print(f"\nTotal Tests: {len(self.test_results)}")
        print(f"Completed: {completed}")
        print(f"Failed: {failed}")

        print("\n" + "=" * 70)
        print("MANUAL REVIEW REQUIRED")
        print("=" * 70)
        print("\nPlease review the answers above to verify:")
        print("1. ✓ Citations are present and correct")
        print("2. ✓ Answers are grounded in retrieved context")
        print("3. ✓ No hallucination (correct 'Not found' behavior)")
        print("4. ✓ Multi-turn conversation works correctly")
        print("5. ✓ Numeric answers are precise (no guessing)")
        print("\n" + "=" * 70 + "\n")


def main():
    """Main entry point for acceptance tests."""
    if not GOOGLE_API_KEY:
        print("❌ Error: GOOGLE_API_KEY not found in environment variables")
        sys.exit(1)

    if len(sys.argv) < 2:
        print("Usage: python test_acceptance.py <path_to_pdf>")
        print("Example: python test_acceptance.py ./document.pdf")
        sys.exit(1)

    pdf_path = sys.argv[1]

    # Run tests
    tests = AcceptanceTests(pdf_path)
    tests.run_all_tests()


if __name__ == "__main__":
    main()
