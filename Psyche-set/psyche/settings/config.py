from dotenv import load_dotenv
import os

env = load_dotenv()

class Config:
    CLAUDE_API_KEY = os.getenv("CLAUDE_API_KEY")
    GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

    MODEL_NAME="claude-sonnet-4-5"
    TEMPERATURE=0.2

    # Ollama config
    ollama_host = os.getenv("OLLAMA_HOST", "http://172.26.144.1:11434")
    ollama_model_qwen = "qwen3:0.6b"
    ollama_qwen_2_dot_5 = "qwen2.5vl:7b"
    ollama_qwen_3_dot_6 = "qwen3.6:27b"
    ollama_guard = "llama-guard3"

if not Config.claude_api_key and not Config.GEMINI_API_KEY:
    raise RuntimeError("AI API key not found.")
    exit(1)