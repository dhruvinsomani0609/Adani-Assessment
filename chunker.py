"""Text chunking module with metadata preservation."""

from typing import List, Dict
import re
from config import CHUNK_SIZE, CHUNK_OVERLAP


class TextChunker:
    """Handles intelligent text chunking with overlap and metadata."""

    def __init__(
        self, chunk_size: int = CHUNK_SIZE, chunk_overlap: int = CHUNK_OVERLAP
    ):
        """
        Initialize chunker with size and overlap parameters.

        Args:
            chunk_size: Target size of each chunk in characters
            chunk_overlap: Number of overlapping characters between chunks
        """
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap

    def chunk_pages(self, pages_text: List[Dict[str, any]]) -> List[Dict[str, any]]:
        """
        Chunk text from multiple pages while preserving metadata.

        Args:
            pages_text: List of page dictionaries with page_number and text

        Returns:
            List of chunk dictionaries with metadata
        """
        all_chunks = []
        chunk_id = 0

        for page_data in pages_text:
            page_num = page_data["page_number"]
            text = page_data["text"]

            # Skip empty pages
            if not text or len(text.strip()) == 0:
                continue

            # Split into sentences for better chunking
            sentences = self._split_into_sentences(text)

            # Create chunks from sentences
            chunks = self._create_chunks_from_sentences(sentences)

            # Add metadata to each chunk
            for chunk_text in chunks:
                all_chunks.append(
                    {
                        "chunk_id": chunk_id,
                        "page_number": page_num,
                        "text": chunk_text,
                        "char_count": len(chunk_text),
                        "citation": f"p{page_num}:c{chunk_id}",
                    }
                )
                chunk_id += 1

        return all_chunks

    def _split_into_sentences(self, text: str) -> List[str]:
        """Split text into sentences using regex."""
        # Split on sentence boundaries
        sentences = re.split(r"(?<=[.!?])\s+", text)
        return [s.strip() for s in sentences if s.strip()]

    def _create_chunks_from_sentences(self, sentences: List[str]) -> List[str]:
        """
        Create overlapping chunks from sentences.

        Args:
            sentences: List of sentence strings

        Returns:
            List of chunk strings
        """
        chunks = []
        current_chunk = []
        current_length = 0

        for sentence in sentences:
            sentence_length = len(sentence)

            # If adding this sentence exceeds chunk size and we have content
            if current_length + sentence_length > self.chunk_size and current_chunk:
                # Save current chunk
                chunks.append(" ".join(current_chunk))

                # Start new chunk with overlap
                # Keep last few sentences for overlap
                overlap_text = " ".join(current_chunk)
                if len(overlap_text) > self.chunk_overlap:
                    # Find sentences that fit in overlap
                    overlap_sentences = []
                    overlap_length = 0
                    for s in reversed(current_chunk):
                        if overlap_length + len(s) <= self.chunk_overlap:
                            overlap_sentences.insert(0, s)
                            overlap_length += len(s)
                        else:
                            break
                    current_chunk = overlap_sentences
                    current_length = overlap_length
                else:
                    current_chunk = []
                    current_length = 0

            # Add sentence to current chunk
            current_chunk.append(sentence)
            current_length += sentence_length + 1  # +1 for space

        # Add final chunk if it has content
        if current_chunk:
            chunks.append(" ".join(current_chunk))

        return chunks
