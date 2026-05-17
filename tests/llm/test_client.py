from types import SimpleNamespace

from costat.llm.client import OpenRouterClient
from costat.session import SessionStore


class FakeCompletions:
    def create(self, **kwargs):
        return SimpleNamespace(
            choices=[SimpleNamespace(message=SimpleNamespace(content="Prompt from model"))],
            usage=SimpleNamespace(prompt_tokens=10, completion_tokens=5, total_tokens=15),
        )


class FakeChat:
    def __init__(self):
        self.completions = FakeCompletions()


class FakeOpenAI:
    def __init__(self):
        self.chat = FakeChat()


def test_openrouter_client_logs_request_and_response(tmp_path) -> None:
    store = SessionStore.create(
        dataset_meta={"filename": "data.csv", "rows": 1, "columns": 1, "schema": {"x": "float"}},
        model="anthropic/claude-3.5-sonnet",
        base_dir=tmp_path,
    )
    client = OpenRouterClient(
        api_key="test-key",
        model="anthropic/claude-3.5-sonnet",
        session_store=store,
        client=FakeOpenAI(),
    )

    text = client.chat(
        pipeline_step="research_question_elicitation",
        messages=[{"role": "user", "content": "Ask me the next question"}],
    )

    assert text == "Prompt from model"
    assert len(store.llm_calls) == 1
    assert store.llm_calls[0].quality is None