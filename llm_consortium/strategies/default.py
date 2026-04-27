from .base import ConsortiumStrategy
from typing import List, Dict, Any
import logging

logger = logging.getLogger(__name__) # Use specific logger

class DefaultStrategy(ConsortiumStrategy):
    """
    The default strategy:
    - Selects all available models configured in the orchestrator.
    - Performs no processing or filtering on the responses before synthesis.
    """

    def __init__(self, orchestrator, params=None):
        super().__init__(orchestrator, params)
        logger.debug("DefaultStrategy initialized.")

    def select_models(self, available_models: Dict[str, int], current_prompt: str, iteration: int) -> Dict[str, int]:
        """Selects all available models defined in the orchestrator's config."""
        pass

    def process_responses(self, successful_responses: List[Dict[str, Any]], iteration: int) -> List[Dict[str, Any]]:
        """Returns the list of successful responses unmodified."""
        pass

    # No need to override update_state or initialize_state as this strategy is stateless.

    def prepare_iteration_prompt(self, model_id: str, instance: int, original_prompt: str, iteration: int) -> str:
        """
        Implements a cache-optimized prompt structure for subsequent iterations.
        Places the long, static original prompt BEFORE the dynamic iteration history.
        """
        pass
