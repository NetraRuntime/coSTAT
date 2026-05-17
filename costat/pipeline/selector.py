from costat.models import QuestionCard


def select_test(question: QuestionCard, assumptions: dict, likert_policy: dict[str, str]) -> str:
    outcome_policy = likert_policy.get(question.outcome_variable)
    if outcome_policy == "ordinal":
        if question.goal == "compare_groups" and question.n_groups == 2 and not question.paired:
            return "mann_whitney_u"
    if question.goal == "compare_groups":
        if question.n_groups == 2 and not question.paired:
            all_normal = all(item["p_value"] >= 0.05 for item in assumptions["normality"].values())
            equal_variance = assumptions["homogeneity"]["passed"]
            if all_normal and equal_variance:
                return "independent_t_test"
            if all_normal and not equal_variance:
                return "welch_t_test"
            return "mann_whitney_u"
        if question.n_groups and question.n_groups >= 3 and not question.paired:
            equal_variance = assumptions.get("homogeneity", {}).get("passed", False)
            if equal_variance:
                return "one_way_anova"
            return "kruskal_wallis"
    if question.goal == "test_association":
        return "pearson_correlation"
    if question.goal == "predict":
        return "linear_regression"
    raise ValueError(f"Unsupported question card: {question}")