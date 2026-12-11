
import json
from typing import Any

def hashtag(topic):
    print("=" * 50)
    print(f"# {topic}")
    print("=" * 50)
    print()


index = 0
def debug(message:str, tier:int=5):
    global index
    E = f"[DEBUG {tier}] {index}: {message}"
    print(E)
    index += 1
    return E
    
def reset_debug()->None:
    global index
    index = 0



def claude_parse_json(text: str | None) -> dict[str, Any] | None:
    """Parse a model's JSON answer, handling cases where the model includes scratchpad text."""
    if not text:
        return None
    text = text.strip()
    
    # Strip markdown code fences if present
    if "```" in text:
        parts = text.split("```")
        for part in parts:
            part = part.strip()
            if part.startswith("json"):
                part = part[4:].strip()
            if part.startswith("{") and part.endswith("}"):
                try:
                    parsed = json.loads(part)
                    if isinstance(parsed, dict):
                        return parsed
                except json.JSONDecodeError:
                    pass

    # Fallback: find the last occurrence of a JSON block starting with { and ending with }
    try:
        start_idx = text.rindex("{")
        end_idx = text.rindex("}") + 1
        json_str = text[start_idx:end_idx]
        parsed = json.loads(json_str)
        if isinstance(parsed, dict):
            return parsed
    except (ValueError, json.JSONDecodeError):
        pass

    #log.warning("Model returned invalid JSON: %.200s", text)
    return None
