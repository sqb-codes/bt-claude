import os
from dotenv import load_dotenv

load_dotenv()

def get_requrired_env(variable_name: str) -> str:
    value = os.getenv(variable_name)
    
    if not value:
        raise ValueError(f"Missing environment variable: {variable_name}")
    
    return value

ANTHROPIC_API_KEY = get_requrired_env("ANTHROPIC_KEY")
CLAUDE_MODEL = get_requrired_env("CLAUDE_MODEL")
MAX_TOKENS = 2000
