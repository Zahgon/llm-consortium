import abc
import os
from typing import Optional, Protocol

import httpx
import numpy as np
import openai


class EmbeddingBackend(Protocol):
    def embed(self, text: str) -> np.ndarray:
        ...

    def dimension(self) -> int:
        ...


class BaseEmbeddingBackend(abc.ABC):
    @abc.abstractmethod
    def embed(self, text: str) -> np.ndarray:
        raise NotImplementedError

    @abc.abstractmethod
    def dimension(self) -> int:
        raise NotImplementedError


class OpenAIBackend(BaseEmbeddingBackend):
    def __init__(self, model: str = "text-embedding-3-small"):
        self.model = model
        self._dimension = 1536




class SentenceTransformerBackend(BaseEmbeddingBackend):
    def __init__(self, model: str = "all-MiniLM-L6-v2"):
        from sentence_transformers import SentenceTransformer

        self.model_name = model
        self._model = SentenceTransformer(model)
        self._dimension = int(self._model.get_sentence_embedding_dimension() or 384)




class ChutesBackend(BaseEmbeddingBackend):
    def __init__(
        self,
        client: Optional[httpx.Client] = None,
        endpoint: str = "https://chutes-qwen-qwen3-embedding-8b.chutes.ai/v1/embeddings",
        model: Optional[str] = None,
        default_dimension: int = 1024,
    ):
        self.client = client or httpx.Client()
        self.endpoint = endpoint
        self.model = model
        self._dimension = default_dimension


