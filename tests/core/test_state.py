from costat.models import PipelineState
from costat.state import advance_state


def test_advance_state_allows_valid_transition() -> None:
    assert advance_state(PipelineState.IDLE, PipelineState.DATA_LOADED) == PipelineState.DATA_LOADED


def test_advance_state_rejects_invalid_transition() -> None:
    try:
        advance_state(PipelineState.IDLE, PipelineState.RESULTS_READY)
    except ValueError as exc:
        assert "Invalid transition" in str(exc)
    else:
        raise AssertionError("Expected ValueError")