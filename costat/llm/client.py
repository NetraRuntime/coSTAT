import time
from typing import Any

from openai import OpenAI

from costat.session import SessionStore


class OpenRouterClient:
    def __init__(
        self,
        api_key: str,
        model: str,
        session_store: SessionStore,
        client: OpenAI | Any | None = None,
    ) -> None:
        self.model = model
        self.session_store = session_store
        self.client = client or OpenAI(
            base_url="https://openrouter.ai/api/v1",
            api_key=api_key,
        )

    def chat(self, pipeline_step: str, messages: list[dict[str, str]], temperature: float = 0.1) -> str:
        request = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
        }
        started = time.perf_counter()
        response = self.client.chat.completions.create(**request)
        latency_ms = int((time.perf_counter() - started) * 1000)
        content = response.choices[0].message.content
        usage = getattr(response, "usage", None)
        usage_payload = {
            "prompt_tokens": getattr(usage, "prompt_tokens", None),
            "completion_tokens": getattr(usage, "completion_tokens", None),
            "total_tokens": getattr(usage, "total_tokens", None),
        }
        self.session_store.add_llm_call(
            pipeline_step=pipeline_step,
            request=request,
            response={"content": content, "usage": usage_payload},
            latency_ms=latency_ms,
        )
        return content


class LocalFallbackClient:
    def __init__(self, session_store: SessionStore, model: str = "local/fallback") -> None:
        self.session_store = session_store
        self.model = model

    def chat(self, pipeline_step: str, messages: list[dict[str, str]], temperature: float = 0.1) -> str:
        request = {
            "model": self.model,
            "messages": messages,
            "temperature": temperature,
        }
        if pipeline_step == "research_question_elicitation":
            content = messages[-1]["content"]
        else:
            content = "Plain English explanation"
        self.session_store.add_llm_call(
            pipeline_step=pipeline_step,
            request=request,
            response={
                "content": content,
                "usage": {
                    "prompt_tokens": None,
                    "completion_tokens": None,
                    "total_tokens": None,
                },
            },
            latency_ms=0,
        )
        return content