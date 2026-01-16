"""Vector store module using FAISS for similarity search."""

import numpy as np
import faiss
from sentence_transformers import SentenceTransformer
from typing import List, Dict, Tuple
from config import EMBEDDING_MODEL, TOP_K_RETRIEVAL


class VectorStore:
    """Handles vector embeddings and similarity search using FAISS."""

    def __init__(self, model_name: str = EMBEDDING_MODEL):
        """
        Initialize vector store with embedding model.

        Args:
            model_name: Name of the sentence-transformer model
        """
        self.model = SentenceTransformer(model_name)
        self.index = None
        self.chunks = []
        self.dimension = None

    def build_index(self, chunks: List[Dict[str, any]]):
        """
        Build FAISS index from text chunks.

        Args:
            chunks: List of chunk dictionaries with text and metadata
        """
        self.chunks = chunks

        # Extract text for embedding
        texts = [chunk["text"] for chunk in chunks]

        # Generate embeddings
        print(f"Generating embeddings for {len(texts)} chunks...")
        embeddings = self.model.encode(texts, show_progress_bar=True)

        # Convert to numpy array
        embeddings = np.array(embeddings).astype("float32")
        self.dimension = embeddings.shape[1]

        # Create FAISS index
        self.index = faiss.IndexFlatL2(self.dimension)
        self.index.add(embeddings)

        print(f"Index built with {self.index.ntotal} vectors")

    def search(self, query: str, top_k: int = TOP_K_RETRIEVAL) -> List[Dict[str, any]]:
        """
        Search for most similar chunks to query.

        Args:
            query: Search query string
            top_k: Number of top results to return

        Returns:
            List of dictionaries with chunk data and similarity scores
        """
        if self.index is None:
            raise ValueError("Index not built. Call build_index first.")

        # Generate query embedding
        query_embedding = self.model.encode([query])
        query_embedding = np.array(query_embedding).astype("float32")

        # Search index
        distances, indices = self.index.search(query_embedding, top_k)

        # Prepare results
        results = []
        for idx, distance in zip(indices[0], distances[0]):
            if idx < len(self.chunks):
                chunk = self.chunks[idx].copy()
                # Convert L2 distance to similarity score (inverse)
                # Lower distance = higher similarity
                chunk["score"] = float(1 / (1 + distance))
                chunk["distance"] = float(distance)
                results.append(chunk)

        return results

    def save_index(self, filepath: str):
        """Save FAISS index to disk."""
        if self.index is not None:
            faiss.write_index(self.index, filepath)

    def load_index(self, filepath: str):
        """Load FAISS index from disk."""
        self.index = faiss.read_index(filepath)
