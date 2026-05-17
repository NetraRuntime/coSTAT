from dataclasses import dataclass, field
from enum import StrEnum
from typing import Any


class PipelineState(StrEnum):
    IDLE = "idle"
    DATA_LOADED = "data_loaded"
    EDA_DONE = "eda_done"
    MISSING_HANDLED = "missing_handled"
    QUESTION_DEFINED = "question_defined"
    ASSUMPTIONS_DONE = "assumptions_done"
    TEST_SELECTED = "test_selected"
    RESULTS_READY = "results_ready"
    EFFECT_SIZES_DONE = "effect_sizes_done"
    POSTHOC_DONE = "posthoc_done"
    EXPLANATION_READY = "explanation_ready"
    DONE = "done"


@dataclass(slots=True)
class QuestionCard:
    goal: str
    outcome_variable: str
    grouping_variable: str | None = None
    paired: bool = False
    n_groups: int | None = None
    predictors: list[str] = field(default_factory=list)


@dataclass(slots=True)
class ConversationTurn:
    turn: int
    role: str
    content: str
    pipeline_step: str | None = None


@dataclass(slots=True)
class LlmCallRecord:
    call_id: str
    pipeline_step: str
    timestamp: str
    request: dict[str, Any]
    response: dict[str, Any]
    latency_ms: int
    quality: int | None = None


@dataclass(slots=True)
class AnalysisBundle:
    dataset: dict[str, Any] = field(default_factory=dict)
    research_question: dict[str, Any] = field(default_factory=dict)
    assumption_checks: dict[str, Any] = field(default_factory=dict)
    test_result: dict[str, Any] = field(default_factory=dict)
    effect_sizes: dict[str, Any] = field(default_factory=dict)
    post_hoc: dict[str, Any] = field(default_factory=dict)
    power: dict[str, Any] = field(default_factory=dict)
    explanation_mode: str = "plain_english"
    output_format: str = "markdown"