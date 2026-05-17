from pathlib import Path

from costat.session import SessionStore


def test_session_store_writes_complete_archive(tmp_path: Path) -> None:
    store = SessionStore.create(
        dataset_meta={"filename": "data.csv", "rows": 2, "columns": 2, "schema": {"x": "float"}},
        model="anthropic/claude-3.5-sonnet",
        base_dir=tmp_path,
    )
    store.add_turn(role="agent", content="Loaded data", pipeline_step="data_ingestion")
    store.add_llm_call(
        pipeline_step="research_question_elicitation",
        request={"messages": []},
        response={"content": "What is the outcome variable?"},
        latency_ms=123,
    )
    store.update_pipeline_results("test_selected", "independent_t_test")
    file_path = store.close()

    payload = file_path.read_text()

    assert '"conversation_history"' in payload
    assert '"llm_calls"' in payload
    assert '"pipeline_results"' in payload