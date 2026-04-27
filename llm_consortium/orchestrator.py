import concurrent.futures
import logging
import re
import uuid
import json
import time
import pathlib
from typing import List, Dict, Any, Optional

import llm

from .strategies.factory import create_strategy
from .db import (
    log_response,
    save_consortium_run,
    save_consortium_member,
    save_arbiter_decision,
    update_consortium_run,
)
from .embeddings.service import EmbeddingService, create_embedding_service
from .geometry import GeometricConfidenceCalculator
from .models import ConsortiumConfig

logger = logging.getLogger(__name__)





class IterationContext:
    def __init__(self, synthesis: Dict[str, Any], model_responses: List[Dict[str, Any]]):
        self.synthesis = synthesis
        self.model_responses = model_responses

class ConsortiumOrchestrator:
    def __init__(self, config: ConsortiumConfig, config_name: Optional[str] = None):
        self.config = config
        self.config_name = config_name
        self.models = config.models
        self.system_prompt = config.system_prompt
        self.confidence_threshold = config.confidence_threshold
        self.max_iterations = config.max_iterations
        self.minimum_iterations = config.minimum_iterations
        self.arbiter = config.arbiter
        self.judging_method = config.judging_method
        self.strategy = create_strategy(config.strategy, self, config.strategy_params)
        self.manual_context = config.manual_context
        self.iteration_history = []
        self._conversation_history = ""
        self.consortium_id = None
        self._embedding_service: Optional[EmbeddingService] = None


    def orchestrate(self, prompt: str, conversation_history: Optional[str] = None, consortium_id: Optional[str] = None) -> Dict[str, Any]:
        """Main entry point for orchestration - chooses method based on config."""
        pass













