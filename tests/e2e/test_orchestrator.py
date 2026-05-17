from pathlib import Path

import pandas as pd

from costat.orchestrator import CoStatOrchestrator


class FakeLlm:
    def chat(self, pipeline_step, messages, temperature=0.1):
        if pipeline_step == "research_question_elicitation":
            return messages[-1]["content"]
        return "Plain English explanation"


def test_orchestrator_runs_full_pipeline(tmp_path: Path) -> None:
    csv_path = tmp_path / "data.csv"
    pd.DataFrame(
        {
            "score": [10, 11, 12, 20, 21, 22],
            "group": ["A", "A", "A", "B", "B", "B"],
        }
    ).to_csv(csv_path, index=False)

    orchestrator = CoStatOrchestrator(base_dir=tmp_path, llm_factory=lambda store, model: FakeLlm())
    result = orchestrator.run(
        dataset_path=csv_path,
        ask_user=lambda prompt: {
            "What is the primary goal: compare groups, test association, predict something, before vs after, or time series?": "compare groups",
            "What is the main outcome variable?": "score",
            "What is the grouping or predictor variable?": "group",
            "How many groups or levels are involved?": "2",
            "Are the observations paired or repeated? Answer yes or no.": "no",
        }[prompt],
    )

    assert result["test_result"]["test"] in {"welch_t_test", "independent_t_test"}
    assert result["interpretation"] == "Plain English explanation"