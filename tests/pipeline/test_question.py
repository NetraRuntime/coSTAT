from itertools import cycle

from costat.models import QuestionCard
from costat.pipeline.question import run_question_dialogue
from costat.session import SessionStore


class FakeLlm:
    def chat(self, pipeline_step, messages, temperature=0.1):
        return messages[-1]["content"]


def test_run_question_dialogue_builds_question_card(tmp_path) -> None:
    answers = iter(["compare groups", "score", "condition", "2", "no"])
    store = SessionStore.create(
        dataset_meta={"filename": "data.csv", "rows": 5, "columns": 2, "schema": {"score": "float"}},
        model="anthropic/claude-3.5-sonnet",
        base_dir=tmp_path,
    )

    card = run_question_dialogue(
        ask_user=lambda _: next(answers),
        llm_client=FakeLlm(),
        session_store=store,
    )

    assert isinstance(card, QuestionCard)
    assert card.goal == "compare_groups"
    assert card.outcome_variable == "score"
    assert card.grouping_variable == "condition"
    assert len(store.conversation_history) == 10