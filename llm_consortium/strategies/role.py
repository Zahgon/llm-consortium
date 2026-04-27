"""Role Strategy for llm-consortium.

This strategy assigns different cognitive roles or personalities to model
instances to prevent AI groupthink and ensure orthogonal perspectives.
"""

from .base import ConsortiumStrategy
from typing import List, Dict, Any, Optional
import random
import logging

logger = logging.getLogger(__name__)

class PersonalityGenerator:
    TRAITS = [
        "Skepticism", "Creativity", "Defensiveness", 
        "Precision", "Candor", "Lateral Thinking", 
        "Pessimism", "Optimism"
    ]



class RoleStrategy(ConsortiumStrategy):
    """
    Strategy that forces models to adopt distinct personas.
    """
    
    DEFAULT_ROLES = [
        "The Generator: Solve this problem linearly and directly. Provide the best standard solution possible.",
        "The Devil's Advocate: You are a skeptical reviewer. Assume the most obvious approaches will fail. Propose a highly defensive or entirely alternative approach.",
        "The Fact Checker: Focus entirely on edge cases, syntax, context, and potential physical or logical constraints in the prompt. Find the flaws."
    ]






    def prepare_iteration_prompt(self, model_id: str, instance: int, original_prompt: str, iteration: int) -> str:
        """
        Implements a cache-optimized prompt structure for subsequent iterations,
        ensuring the role or personality is heavily reflected.
        """
        pass
