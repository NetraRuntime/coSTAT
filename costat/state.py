from costat.models import PipelineState


VALID_TRANSITIONS: dict[PipelineState, set[PipelineState]] = {
    PipelineState.IDLE: {PipelineState.DATA_LOADED},
    PipelineState.DATA_LOADED: {PipelineState.EDA_DONE},
    PipelineState.EDA_DONE: {PipelineState.MISSING_HANDLED},
    PipelineState.MISSING_HANDLED: {PipelineState.QUESTION_DEFINED},
    PipelineState.QUESTION_DEFINED: {PipelineState.ASSUMPTIONS_DONE},
    PipelineState.ASSUMPTIONS_DONE: {PipelineState.TEST_SELECTED},
    PipelineState.TEST_SELECTED: {PipelineState.RESULTS_READY},
    PipelineState.RESULTS_READY: {PipelineState.EFFECT_SIZES_DONE},
    PipelineState.EFFECT_SIZES_DONE: {PipelineState.POSTHOC_DONE, PipelineState.EXPLANATION_READY},
    PipelineState.POSTHOC_DONE: {PipelineState.EXPLANATION_READY},
    PipelineState.EXPLANATION_READY: {PipelineState.DONE},
    PipelineState.DONE: set(),
}


def advance_state(current: PipelineState, target: PipelineState) -> PipelineState:
    if target not in VALID_TRANSITIONS[current]:
        raise ValueError(f"Invalid transition: {current} -> {target}")
    return target