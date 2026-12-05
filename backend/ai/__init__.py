"""DetectLens AI provider layer: adapters, factory, and prompt templates."""

from .anthropic import AnthropicAdapter
from .base import (
    AIError,
    ChatMessage,
    LLMAdapter,
    ai_available,
    get_adapter,
)
from .ollama import OllamaAdapter
from .openai_compat import OpenAICompatAdapter
from .prompts import (
    build_redacted_context,
    draft_rule,
    explain_finding,
    explain_rule,
    nl_posture_query,
    redact_prompt_payload,
    report_narrative,
    suppression_proposal,
)

__all__ = [
    "AIError",
    "AnthropicAdapter",
    "ChatMessage",
    "LLMAdapter",
    "OllamaAdapter",
    "OpenAICompatAdapter",
    "ai_available",
    "build_redacted_context",
    "draft_rule",
    "explain_finding",
    "explain_rule",
    "get_adapter",
    "nl_posture_query",
    "redact_prompt_payload",
    "report_narrative",
    "suppression_proposal",
]
