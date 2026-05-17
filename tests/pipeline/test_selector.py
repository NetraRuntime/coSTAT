from costat.models import QuestionCard
from costat.pipeline.selector import select_test


def test_select_test_chooses_welch_when_variances_fail() -> None:
    question = QuestionCard(
        goal="compare_groups",
        outcome_variable="score",
        grouping_variable="group",
        paired=False,
        n_groups=2,
    )
    assumptions = {
        "normality": {"A": {"p_value": 0.5}, "B": {"p_value": 0.5}},
        "homogeneity": {"p_value": 0.01, "passed": False},
    }

    assert select_test(question, assumptions, likert_policy={}) == "welch_t_test"