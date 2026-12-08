"""LLM intent classifier: understands messages the keyword router can't."""
from typing import Literal

import anthropic
from pydantic import BaseModel

MODEL = "claude-opus-5"

SYSTEM = (
    "You classify messages sent to a deployment support bot. "
    "deploy = wants to release, ship or roll out code. "
    "status = asks whether the service is up, healthy or broken. "
    "help = asks how to use or set up the bot, or where docs are. "
    "fallback = anything else."
)


class Intent(BaseModel):
    intent: Literal["deploy", "status", "help", "fallback"]


def classify(message: str, client: anthropic.Anthropic | None = None) -> str:
    client = client or anthropic.Anthropic()  # reads ANTHROPIC_API_KEY
    response = client.beta.messages.parse(
        model=MODEL,
        max_tokens=1024,
        output_config={"effort": "low"},
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",
        system=SYSTEM,
        messages=[{"role": "user", "content": message}],
        output_format=Intent,
    )
    if response.stop_reason == "refusal" or response.parsed_output is None:
        return "fallback"
    return response.parsed_output.intent
