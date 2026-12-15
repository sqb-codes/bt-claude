"""
Provide a reusable interface for communicating with Anthropic's Claude Messages API
Responsibilities:
1. Init the Anthropic client
2. Send prompts to Claude
3. Extract the text from API response
4. Handle common API errors
"""

import anthropic

from config import (
    ANTHROPIC_API_KEY,
    CLAUDE_DEFAULT_MODEL,
    MAX_TOKENS
)

class ClaudeClient:
    """
    Reusabel Claude API Client
    """

    def __init__(self):
        """
        Initialize the Anthropic SDK client
        """
        self.client = anthropic.Anthropic(api_key=ANTHROPIC_API_KEY)
        self.model = CLAUDE_DEFAULT_MODEL
        self.max_tokens = MAX_TOKENS

    def request_tool_selection(
        self,
        user_prompt: str,
        tools: list[dict],
        system_prompt: str,
        model: str | None = None
    ):
        """
        Ask Claude to decide whether to use one of the supplied tools.

        Unlike generate_response(), this method returns the complete
        API response so we can inspect tool_use blocks.
        """

        response = self.client.messages.create(
            model=model or self.model,
            max_tokens=1024,
            system=system_prompt,
            messages=[
                {
                    "role": "user",
                    "content": user_prompt
                }
            ],
            tools=tools,
            tool_choice={"type": "auto"}
        )

        return response

    def generate_response(self, 
                          user_prompt:str, 
                          system_prompt:str, 
                          conversation_history: list[dict[str, str]]) -> str:
        
        if not user_prompt:
            raise ValueError("User prompt is missing")

        messages = list(conversation_history or [])

        try:
            messages.append({
                "role": "user",
                "content": user_prompt
            })
            # Send request using Messages API
            response = self.client.messages.create(
                model=self.model,
                system=system_prompt,
                max_tokens=self.max_tokens,
                messages=messages,
                # stream=True
            )

            # for event in response:
            #     print(event)

            # with self.client.messages.stream(
            #     model=self.model,
            #     system=system_prompt,
            #     max_tokens=self.max_tokens,
            #     messages=[
            #         {'role': 'user', 'content': user_prompt}
            #     ]
            # ) as stream:
            #     for text in stream.text_stream:
            #         print(text, end="")

            text_parts = [
                block.text
                for block in response.content
                if block.type == "text"
            ]

            return "\n".join(text_parts)

        except anthropic.AuthenticationError as ex:
            raise RuntimeError("Authentical failed...")

        except anthropic.RateLimitError as ex:
            raise RuntimeError("API rate limit reached...")
