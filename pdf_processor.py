"""PDF processing and text extraction module."""

import fitz  # PyMuPDF
from typing import List, Dict
import re


class PDFProcessor:
    """Handles PDF text extraction with page-level metadata."""

    def __init__(self, pdf_path: str):
        """Initialize PDF processor with file path."""
        self.pdf_path = pdf_path
        self.doc = None
        self.pages_text = []

    def extract_text(self) -> List[Dict[str, any]]:
        """
        Extract text from PDF page by page.

        Returns:
            List of dictionaries with page number and text content
        """
        self.doc = fitz.open(self.pdf_path)
        self.pages_text = []

        for page_num in range(len(self.doc)):
            page = self.doc[page_num]
            text = page.get_text()

            # Clean up text
            text = self._clean_text(text)

            self.pages_text.append(
                {
                    "page_number": page_num + 1,  # 1-indexed for user-facing
                    "text": text,
                    "char_count": len(text),
                }
            )

        return self.pages_text

    def _clean_text(self, text: str) -> str:
        """Clean extracted text by removing excessive whitespace."""
        # Remove excessive newlines
        text = re.sub(r"\n{3,}", "\n\n", text)
        # Remove excessive spaces
        text = re.sub(r" {2,}", " ", text)
        # Strip leading/trailing whitespace
        text = text.strip()
        return text

    def get_page_count(self) -> int:
        """Get total number of pages in PDF."""
        if self.doc is None:
            self.doc = fitz.open(self.pdf_path)
        return len(self.doc)

    def close(self):
        """Close the PDF document."""
        if self.doc:
            self.doc.close()
