import hashlib
import logging
import threading
from collections import OrderedDict
from typing import Optional, Sequence

import numpy as np

from .backends import BaseEmbeddingBackend, ChutesBackend, OpenAIBackend, SentenceTransformerBackend

logger = logging.getLogger(__name__)


class EmbeddingService:
    def __init__(self, backend: BaseEmbeddingBackend, cache_enabled: bool = True, cache_size: int = 256):
        self.backend = backend
        self.cache_enabled = cache_enabled
        self.cache_size = cache_size
        self._cache: OrderedDict[str, np.ndarray] = OrderedDict()
        self._lock = threading.Lock()





