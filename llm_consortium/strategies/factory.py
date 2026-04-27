from .base import ConsortiumStrategy
from .default import DefaultStrategy
from .elimination import EliminationStrategy
from .role import RoleStrategy
from .voting import VotingStrategy

# Try to import SemanticClusteringStrategy - requires embeddings extras
try:
    from .semantic import SemanticClusteringStrategy
    SEMANTIC_AVAILABLE = True
except ImportError as e:
    SEMANTIC_AVAILABLE = False
    SemanticClusteringStrategy = None
    _semantic_import_error = str(e)

from typing import Dict, Any, Optional, Type, TYPE_CHECKING
import logging
import importlib

logger = logging.getLogger(__name__)

if TYPE_CHECKING:
    from llm_consortium import ConsortiumOrchestrator

# --- Strategy Registry ---
_strategy_registry: Dict[str, Type[ConsortiumStrategy]] = {
    "default": DefaultStrategy,
    "elimination": EliminationStrategy,
    "role": RoleStrategy,
    "voting": VotingStrategy,
}

_strategy_descriptions: Dict[str, str] = {
    "default": "Run all configured members and synthesize their responses.",
    "elimination": "Use arbiter ranking to remove weaker models across iterations.",
    "role": "Assign distinct cognitive roles or personalities to member instances.",
    "voting": "Group similar answers and prefer the consensus cluster.",
}

# Conditionally add semantic strategy if available
if SEMANTIC_AVAILABLE:
    _strategy_registry["semantic"] = SemanticClusteringStrategy
    _strategy_descriptions["semantic"] = "Cluster response embeddings and keep the densest semantic consensus region."
else:
    logger.debug(f"SemanticClusteringStrategy not available: {_semantic_import_error}")


def list_available_strategies() -> Dict[str, Dict[str, str]]:
    """Return discoverable built-in strategies with human-readable descriptions."""
    pass


def create_strategy(strategy_name: Optional[str], orchestrator: 'ConsortiumOrchestrator', params: Optional[Dict[str, Any]] = None) -> ConsortiumStrategy:
    """
    Factory function to create and initialize strategy instances based on name.
    """
    pass
