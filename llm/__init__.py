"""
LLM module for language model interactions.
Supports Gemini API with fallback to local processing.
"""

from llm.llm_client import summarize_with_llm

__all__ = ['summarize_with_llm']
