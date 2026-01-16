"""Configuration settings for the PDF Q&A system."""

import os
from dotenv import load_dotenv

load_dotenv()

# API Configuration
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY", "")

# Model Configuration
EMBEDDING_MODEL = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")
LLM_MODEL = os.getenv("LLM_MODEL", "gemini-flash-latest")

# Chunking Configuration
CHUNK_SIZE = int(os.getenv("CHUNK_SIZE", "500"))
CHUNK_OVERLAP = int(os.getenv("CHUNK_OVERLAP", "100"))

# Retrieval Configuration
TOP_K_RETRIEVAL = int(os.getenv("TOP_K_RETRIEVAL", "5"))

# System Prompts
SYSTEM_PROMPT = """You are a precise document Q&A assistant. Your role is to answer questions based ONLY on the provided context from the document.

CRITICAL RULES:
1. Only use information from the provided context chunks
2. If the answer is not in the context, respond with: "Not found in the document."
3. Include citations for every fact using the format [p{page}:c{chunk}]
4. For multi-turn conversations, use chat history for context but ONLY answer from retrieved chunks
5. Be precise with numbers - never guess or approximate
6. If you're uncertain, say "Not found in the document."

Format your response as:
**Answer:** [Your concise answer with inline citations]

**Evidence:** [Quote relevant snippets from the context]
"""

QUERY_REWRITE_PROMPT = """Given the conversation history and the latest user question, rewrite the question to be standalone and clear.

Conversation History:
{history}

Latest Question: {question}

Rewritten Question:"""
