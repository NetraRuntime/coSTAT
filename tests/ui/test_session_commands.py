import json
from pathlib import Path

from costat.session_export import export_training_data, list_sessions


def test_export_training_data_filters_quality_and_writes_jsonl(tmp_path: Path) -> None:
    session_path = tmp_path / "session.json"
    session_path.write_text(
        json.dumps(
            {
                "llm_calls": [
                    {
                        "quality": 1,
                        "request": {"messages": [{"role": "user", "content": "Hi"}]},
                        "response": {"content": "Hello"},
                    },
                    {
                        "quality": 0,
                        "request": {"messages": [{"role": "user", "content": "Bad"}]},
                        "response": {"content": "Ignore"},
                    },
                ]
            }
        ),
        encoding="utf-8",
    )

    output_path = tmp_path / "train.jsonl"
    export_training_data(tmp_path, output_path, quality=1)

    lines = output_path.read_text().strip().splitlines()
    assert len(lines) == 1
    assert '"messages"' in lines[0]


def test_list_sessions_returns_json_files(tmp_path: Path) -> None:
    (tmp_path / "a.json").write_text("{}", encoding="utf-8")
    (tmp_path / "b.json").write_text("{}", encoding="utf-8")
    assert len(list_sessions(tmp_path)) == 2