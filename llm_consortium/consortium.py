class Consortium:
    def __init__(self, config: Config):
        self.config = config
        self.manual_context = config.manual_context
        self.judging_method = config.judging_method

    def _get_arbiter_template(self) -> str:
        """Get appropriate template based on context mode and judging method"""
        pass
    
    def _get_arbiter_system_prompt(self) -> str:
        """Get the arbiter system prompt from config"""
        pass
    
    def _build_iteration_focus(self, synthesis_result: Dict[str, Any]) -> str:
        """Create concise focus for next iteration"""
        pass
    
    def _log_token_efficiency(self, original_tokens: int, lean_tokens: int) -> None:
        """Log token usage efficiency metrics"""
        pass
    
    def _synthesize_responses_automatic(
        self,
        original_prompt: str,
        responses: List[Dict[str, Any]],
        iteration: int
    ) -> Dict[str, Any]:
        """Synthesize responses using automatic context with lean prompts"""
        pass
