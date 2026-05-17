from costat.pipeline.explanation import generate_explanation


class FakeLlm:
    def chat(self, pipeline_step, messages, temperature=0.1):
        return "Plain English explanation"


def test_generate_explanation_uses_llm_and_mode() -> None:
    result = generate_explanation(
        llm_client=FakeLlm(),
        mode="plain_english",
        analysis={"test": "welch_t_test", "p_value": 0.006, "effect_size": {"cohens_d": 0.71}},
    )

    assert result == "Plain English explanation"