"""
Vector retrieval (RAG Module 3).

This module will host vector-based search using embeddings.
For now, it only defines the interface and placeholders.
"""

from typing import List, Dict


def search_vector(query: str, k: int = 5) -> List[Dict]:
    """
    Placeholder for vector-based retrieval.

    Args:
        query: User query text
        k: Number of top documents to retrieve

    Returns:
        A list of documents (same schema as BM25 retrieval)
    """
    raise NotImplementedError("Vector retrieval not implemented yet.")
