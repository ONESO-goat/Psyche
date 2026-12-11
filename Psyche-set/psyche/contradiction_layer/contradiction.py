from typing import (
    Final, 
    final, 
    Any,
    LiteralString, 
    Sequence
)

import anthropic
from helpers.python_.debugging_utils import claude_parse_json

from settings import config, constraints

class ContradictionAgent:
    def __init__(self, ai_model: str = "claude"):
        ai_model = ai_model.lower().strip()
        if ai_model not in constraints.Constraints.VALID_AI_MODELS:
            raise RuntimeError(f"'{ai_model}' is not valid")

        self.backend = ai_model
        self.ai, self.ai_model = self._initAgent(ai_model=self.backend)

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
            self.lazy_err("contradiction_layer/contradiction.py")

    def fact_check(self, general_theory: Sequence[str]): # read only
        """Agent fact checks the general's statement. This is for accuracy"""

        
        if self.backend == "claude":
            return self._claude(general_theory)
        else:
            self.lazy_err("contradiction_layer/fact_check.py")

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


    def _claude(self, general_theory: str) -> dict[str, Any] | None:
        try:
          

            response = self.ai.messages.create(
                model=self.ai_model,
                max_tokens=constraints.Constraints.MAX_TOKENS,
                system=self.prompt,
                messages=[
                    {
                        "role": "user",
                        "content": [
                            {
                                "type": "text",
                                "text": general_theory
                                
                            },
                            {
                                "type": "text",
                                "text": self.prompt
                            }
                        ],
                    }
                ],
            )
            
            # Extract text blocks and ensure it starts with the opening brace
            text_content = "".join([block.text for block in response.content if hasattr(block, "text")])
            if not text_content.strip().startswith("{"):
                text_content = "{" + text_content
                
            return claude_parse_json(text_content)
        except Exception:
            #log.exception("Claude request failed")
            return None

    def lazy_err(self, f:str):
        raise NotImplementedError(f"""
            {f}: '{self.backend}' either is invalid or not yet implemented.
        """)
