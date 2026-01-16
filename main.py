"""Main application for PDF Q&A system with grounded citations."""

import sys
import os
from typing import Dict
from pdf_processor import PDFProcessor
from chunker import TextChunker
from vector_store import VectorStore
from qa_engine import QAEngine
from config import GOOGLE_API_KEY


class PDFQASystem:
    """Main PDF Q&A system orchestrator."""

    def __init__(self, pdf_path: str):
        """
        Initialize PDF Q&A system.

        Args:
            pdf_path: Path to PDF file
        """
        self.pdf_path = pdf_path
        self.pdf_processor = None
        self.chunker = TextChunker()
        self.vector_store = VectorStore()
        self.qa_engine = QAEngine()
        self.chunks = []
        self.indexed = False

    def ingest_and_index(self):
        """Ingest PDF and build search index."""
        print(f"\n{'='*60}")
        print(f"INGESTION & INDEXING")
        print(f"{'='*60}")

        # Step 1: Extract text from PDF
        print(f"\n[1/3] Extracting text from PDF: {self.pdf_path}")
        self.pdf_processor = PDFProcessor(self.pdf_path)
        pages_text = self.pdf_processor.extract_text()
        print(f"✓ Extracted text from {len(pages_text)} pages")

        # Step 2: Chunk text
        print(f"\n[2/3] Chunking text with metadata...")
        self.chunks = self.chunker.chunk_pages(pages_text)
        print(f"✓ Created {len(self.chunks)} chunks")

        # Step 3: Build vector index
        print(f"\n[3/3] Building vector search index...")
        self.vector_store.build_index(self.chunks)
        print(f"✓ Index built successfully")

        self.indexed = True
        print(f"\n{'='*60}")
        print(f"INDEXING COMPLETE")
        print(f"{'='*60}\n")

    def ask_question(self, question: str, show_debug: bool = True) -> Dict:
        """
        Ask a question and get grounded answer with citations.

        Args:
            question: User's question
            show_debug: Whether to show retrieval debug info

        Returns:
            Dictionary with answer and metadata
        """
        if not self.indexed:
            raise ValueError("PDF not indexed. Call ingest_and_index() first.")

        # Rewrite query if there's conversation history
        search_query = self.qa_engine.rewrite_query(question)
        if search_query != question:
            print(f"\n[Query Rewrite] {search_query}")

        # Retrieve relevant chunks
        retrieved_chunks = self.vector_store.search(search_query)

        # Generate answer
        result = self.qa_engine.answer_question(question, retrieved_chunks, show_debug)

        return result

    def display_result(self, result: Dict):
        """
        Display Q&A result in formatted way.

        Args:
            result: Result dictionary from ask_question
        """
        print(f"\n{'='*60}")
        print(f"QUESTION: {result['question']}")
        print(f"{'='*60}")
        print(f"\n{result['answer']}")

        if "debug" in result:
            print(f"\n{'-'*60}")
            print(f"RETRIEVAL DEBUG ({result['retrieved_chunks']} chunks)")
            print(f"{'-'*60}")
            for i, chunk in enumerate(result["debug"]["chunks"], 1):
                print(
                    f"\n[{i}] {chunk['citation']} (page {chunk['page']}) - Score: {chunk['score']:.4f}"
                )
                print(f"    {chunk['text']}")

        print(f"\n{'='*60}\n")

    def run_interactive(self):
        """Run interactive chat loop."""
        print(f"\n{'='*60}")
        print(f"INTERACTIVE Q&A MODE")
        print(f"{'='*60}")
        print(f"\nCommands:")
        print(f"  - Type your question and press Enter")
        print(f"  - Type 'reset' to clear conversation history")
        print(f"  - Type 'quit' or 'exit' to end session")
        print(f"\n{'='*60}\n")

        while True:
            try:
                question = input("You: ").strip()

                if not question:
                    continue

                if question.lower() in ["quit", "exit", "q"]:
                    print("\nGoodbye!")
                    break

                if question.lower() == "reset":
                    self.qa_engine.reset_conversation()
                    print("\n✓ Conversation history cleared\n")
                    continue

                # Ask question
                result = self.ask_question(question, show_debug=True)
                self.display_result(result)

            except KeyboardInterrupt:
                print("\n\nGoodbye!")
                break
            except Exception as e:
                print(f"\n❌ Error: {e}\n")


def main():
    """Main entry point."""
    # Check for API key
    if not GOOGLE_API_KEY:
        print("❌ Error: GOOGLE_API_KEY not found in environment variables")
        print("Please create a .env file with your Google Gemini API key")
        sys.exit(1)

    # Check for PDF path argument
    if len(sys.argv) < 2:
        print("Usage: python main.py <path_to_pdf>")
        print("Example: python main.py ./document.pdf")
        sys.exit(1)

    pdf_path = sys.argv[1]

    # Check if PDF exists
    if not os.path.exists(pdf_path):
        print(f"❌ Error: PDF file not found: {pdf_path}")
        sys.exit(1)

    # Initialize system
    print(f"\n🚀 Starting PDF Q&A System...")
    qa_system = PDFQASystem(pdf_path)

    # Ingest and index
    qa_system.ingest_and_index()

    # Run interactive mode
    qa_system.run_interactive()


if __name__ == "__main__":
    main()
