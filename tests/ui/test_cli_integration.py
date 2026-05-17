from pathlib import Path

import pandas as pd

from costat.cli import main


def test_main_runs_analyze_command(tmp_path: Path, monkeypatch) -> None:
    csv_path = tmp_path / "data.csv"
    pd.DataFrame({"score": [1, 2, 3, 4], "group": ["A", "A", "B", "B"]}).to_csv(csv_path, index=False)

    calls: list[tuple[str, str]] = []

    def fake_run(self, dataset_path: Path, ask_user):
        calls.append((str(dataset_path), ask_user("prompt")))
        return {"test_result": {"test": "independent_t_test"}}

    monkeypatch.setattr("builtins.input", lambda prompt="": "compare groups")
    monkeypatch.setattr("costat.orchestrator.CoStatOrchestrator.run", fake_run)

    exit_code = main(["analyze", str(csv_path)])

    assert exit_code == 0
    assert calls == [(str(csv_path), "compare groups")]