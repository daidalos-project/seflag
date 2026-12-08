"""Deprecated (backends.embeddings): the old location of the embedding backends, kept for existing imports.

Use :class:`seflag.backends.base.EmbeddingBackend` and :class:`seflag.backends.gensim.GensimBackend` instead.
"""

from seflag import deprecations
from seflag.backends.base import EmbeddingBackend
from seflag.backends.gensim import GensimBackend

__all__ = ["EmbeddingBackend", "GensimBackend"]

deprecations.warn("backends.embeddings")
