from typing import (
    Final, 
    final, 
    LiteralString, 
    Sequence
)
import anthropic

from settings import config, constraints

class ContradictionAgent:
    def __init__(self, ai_model: str = "claude"):
        if ai_model not in constraints.Constraints.VALID_AI_MODELS:
            raise RuntimeError(f"'{ai_model}' is not valid")
        
        self.ai, self.ai_model = self._initAgent(ai_model=ai_model)

    def _initAgent(self, ai_model: Sequence[str]):
        if ai_model == "ollama":
            raise NotImplementedError("""
                (contradiction_layer/contradiction.py): Ollama isn't being used as of now. 
                Due to its slow processing, low access to the internet, and high errors, ollama is put on hold.
            """)
        
        if ai_model == "claude":
            
            claude = anthropic.Anthropic(api_key=config.Config.CLAUDE_API_KEY)
            # Falls back to Claude 3.5 Sonnet if not defined in Config
            #self.claude_model = getattr(Config, "claude_model", "claude-3-5-sonnet-20241022")
            claude_model = getattr(config.Config, "claude_model", "claude-sonnet-5-5")
            return claude, claude_model
        else:
            raise NotImplementedError(f"""
                    (contradiction_layer/contradiction.py): '{ai_model}' either is invalid or not yet implemented.
                """)

    def fact_check(general_theory: Sequence[str]): # read only
        pass

    @final
    @property
    def prompt():
        """For now, the contradiction layer will just be rule based. AI pretty much just fact checks"""
        # TODO: Make the prompt better
        PROMPT: Final[LiteralString] = """

        Fact check 

        """.strip()


        return PROMPT

    @property
    def version():
        return "1.0"