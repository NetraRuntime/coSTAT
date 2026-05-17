from costat.models import QuestionCard


QUESTION_SEQUENCE = [
    ("goal", "What is the primary goal: compare groups, test association, predict something, before vs after, or time series?"),
    ("outcome", "What is the main outcome variable?"),
    ("grouping", "What is the grouping or predictor variable?"),
    ("n_groups", "How many groups or levels are involved?"),
    ("paired", "Are the observations paired or repeated? Answer yes or no."),
]


def normalize_goal(value: str) -> str:
    mapping = {
        "compare groups": "compare_groups",
        "test association": "test_association",
        "predict something": "predict",
        "before vs after": "before_after",
        "time series": "time_series",
    }
    return mapping.get(value.strip().lower(), value.strip().lower().replace(" ", "_"))


def run_question_dialogue(ask_user, llm_client, session_store) -> QuestionCard:
    answers: dict[str, str] = {}
    for key, seed_prompt in QUESTION_SEQUENCE:
        agent_prompt = llm_client.chat(
            pipeline_step="research_question_elicitation",
            messages=[{"role": "user", "content": seed_prompt}],
        )
        session_store.add_turn("agent", agent_prompt, "research_question_elicitation")
        user_answer = ask_user(agent_prompt)
        session_store.add_turn("user", user_answer, "research_question_elicitation")
        answers[key] = user_answer
    return QuestionCard(
        goal=normalize_goal(answers["goal"]),
        outcome_variable=answers["outcome"],
        grouping_variable=answers["grouping"],
        paired=answers["paired"].strip().lower() == "yes",
        n_groups=int(answers["n_groups"]),
    )