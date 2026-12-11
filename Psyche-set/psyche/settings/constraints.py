from enum import Enum

class Constraints(Enum):
    PSYCHE_VERSION = "1.0"
    CONTRADICTION_LAYER_VERSION = "1.0"

    MAX_TOKENS = 5000

    VALID_AI_MODELS = {"claude", "gemini", "ollama"}