from typing import (
    Final, 
    final, 
    Any,
    LiteralString, 
    Sequence,
    TYPE_CHECKING
)

import anthropic
from helpers.python_.debugging_utils import claude_parse_json
from ._default_structure import default_options
from settings import config, constraints
from helpers.python_.exceptions_helpers import ContradictionError
if TYPE_CHECKING:
    from helpers.python_.metadata_structs import GeneralAgent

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

    
    def fact_check(self, general_theory: Sequence[str], options:dict[str,Any]={}): # read only
        """Agent fact checks the general's statement. This is for accuracy.
        For now, the contradiction layer will just be rule based. AI pretty much just fact checks"""

        """
            Structure includes general details that would be added to the prompt.
            options = {
                "structure": {"general": General}
            }
        """

        errMsg = "Contradiction layer failed to capture General in structure: "
                
        options = default_options() | options # this is combining options with the default, overlapping 

        generals_details: str = ""
        
        general = options.get("structured").get("general")
                    
        if general is not None:
            if not isinstance(general, GeneralAgent) or not general.general_id:
                raise ContradictionError(
                    errMsg+"general is invalid or missing parameters (e.q. general_id)"
                )
            
            generals_details = f"""
                The General's ID: {general.general_id}
                The General's Niche: {general.domain}
                The General's Type: {general.type}
            """

        system_prompt = self.prompt(generals_details=generals_details)
            

        if self.backend == "claude":
            return self._claude(general_theory=general_theory, system_prompt=system_prompt)
        else:
            self.lazy_err("contradiction_layer/fact_check.py")

    @final
    def prompt(details:str = "")->str:
        """Build the system prompt for the contradiction-detection layer."""

        context_block = f"General Details:\n{details.strip()}\n\n" if details.strip() else ""

        return (
            f"{context_block}"
            "Role: You are a strict fact-checking and contradiction-detection layer.\n"
            "Task: Evaluate the user's claim against the provided Reference Context (and verified facts if no context is given).\n\n"
            "Instructions:\n"
            "- Identify any direct contradictions, logical inconsistencies, or unsupported assertions.\n"
            "- Quote the exact conflicting text from the Reference Context when a contradiction is found.\n"
            "- Do not assume or extrapolate beyond what is explicitly stated.\n"
            "- Classify the result strictly as: CONTRADICTION, SUPPORTED, or UNVERIFIABLE.\n"
            "- Provide a brief, objective explanation for your classification."
    ).strip()



    @property
    def version():
        return "1.0"


    def _claude(self, general_theory: str, system_prompt:str) -> dict[str, Any] | None:
        try:
          

            response = self.ai.messages.create(
                model=self.ai_model,
                max_tokens=constraints.Constraints.MAX_TOKENS,
                system=system_prompt,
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
                                "text": system_prompt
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

   
