from typing import final, Any

@final
def default_options()->dict[str, dict[Any]]:
    return {
        "structure": {"general": None},
    }