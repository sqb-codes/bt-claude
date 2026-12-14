import os
from dotenv import load_dotenv

load_dotenv()

def get_required_env(variable_name: str) -> str:
    value = os.getenv(variable_name)
    
    if not value:
        raise ValueError(f"Missing environment variable: {variable_name}")
    
    return value

ANTHROPIC_API_KEY = get_required_env("ANTHROPIC_KEY")
MAX_TOKENS = 2000

# Model configurations
CLAUDE_DEFAULT_MODEL = get_required_env("CLAUDE_MODEL")
CLAUDE_HAIKU_MODEL = get_required_env("CLAUDE_HAIKU_MODEL")
CLAUDE_SONNET_MODEL = get_required_env("CLAUDE_SONNET_MODEL")
CLAUDE_OPUS_MODEL = get_required_env("CLAUDE_OPUS_MODEL")


