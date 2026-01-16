"""Q&A engine with grounded answers and citations."""

import google.generativeai as genai
from typing import List, Dict, Tuple
from config import GOOGLE_API_KEY, LLM_MODEL, SYSTEM_PROMPT, QUERY_REWRITE_PROMPT


class QAEngine:
    """Handles conversational Q&A with grounding and citations."""

    def __init__(self, api_key: str = GOOGLE_API_KEY, model: str = LLM_MODEL):
        """
        Initialize Q&A engine with Google Gemini client.

        Args:
            api_key: Google API key
            model: Gemini model name
        """
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(
            model_name=model,
            generation_config={
                "temperature": 0.1,
                "max_output_tokens": 500,
            },
        )
        self.conversation_history = []

    def answer_question(
        self,
        question: str,
        retrieved_chunks: List[Dict[str, any]],
        show_debug: bool = True,
    ) -> Dict[str, any]:
        """
        Generate answer with citations based on retrieved chunks.

        Args:
            question: User's question
            retrieved_chunks: List of retrieved chunk dictionaries
            show_debug: Whether to include debug information

        Returns:
            Dictionary with answer, citations, and optional debug info
        """
        # Build context from retrieved chunks
        context = self._build_context(retrieved_chunks)

        # Build conversation history string
        history_str = ""
        for i in range(0, len(self.conversation_history[-6:]), 2):  # Last 3 Q&A pairs
            if i + 1 < len(self.conversation_history):
                q = self.conversation_history[i]["content"]
                a = self.conversation_history[i + 1]["content"]
                history_str += f"\nPrevious Q: {q}\nPrevious A: {a}\n"

        # Prepare prompt with system instructions, history, and current question
        prompt = f"""{SYSTEM_PROMPT}

{history_str}

Context from document:
{context}

Question: {question}"""

        # Get response from Gemini
        response = self.model.generate_content(prompt)
        answer = response.text

        # Update conversation history
        self.conversation_history.append({"role": "user", "content": question})
        self.conversation_history.append({"role": "assistant", "content": answer})

        # Prepare result
        result = {
            "question": question,
            "answer": answer,
            "retrieved_chunks": len(retrieved_chunks),
        }

        # Add debug information if requested
        if show_debug:
            result["debug"] = {
                "chunks": [
                    {
                        "citation": chunk["citation"],
                        "page": chunk["page_number"],
                        "score": chunk["score"],
                        "text": (
                            chunk["text"][:200] + "..."
                            if len(chunk["text"]) > 200
                            else chunk["text"]
                        ),
                    }
                    for chunk in retrieved_chunks
                ]
            }

        return result

    def _build_context(self, chunks: List[Dict[str, any]]) -> str:
        """
        Build context string from retrieved chunks with citations.

        Args:
            chunks: List of chunk dictionaries

        Returns:
            Formatted context string
        """
        context_parts = []
        for chunk in chunks:
            citation = chunk["citation"]
            text = chunk["text"]
            context_parts.append(f"[{citation}] {text}")

        return "\n\n".join(context_parts)

    def rewrite_query(self, question: str) -> str:
        """
        Rewrite query based on conversation history for better retrieval.

        Args:
            question: Current user question

        Returns:
            Rewritten standalone question
        """
        if not self.conversation_history:
            return question

        # Build history string
        history_parts = []
        for i in range(0, len(self.conversation_history), 2):
            if i + 1 < len(self.conversation_history):
                q = self.conversation_history[i]["content"]
                a = self.conversation_history[i + 1]["content"]
                history_parts.append(f"Q: {q}\nA: {a}")

        history_str = "\n\n".join(history_parts[-3:])  # Last 3 exchanges

        # Get rewritten query
        prompt = QUERY_REWRITE_PROMPT.format(history=history_str, question=question)

        # Create a temporary model with different temperature for query rewriting
        rewrite_model = genai.GenerativeModel(
            model_name="gemini-flash-latest",
            generation_config={
                "temperature": 0.3,
                "max_output_tokens": 100,
            },
        )

        response = rewrite_model.generate_content(prompt)
        rewritten = response.text.strip()
        return rewritten

    def reset_conversation(self):
        """Clear conversation history."""
        self.conversation_history = []
