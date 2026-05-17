import json
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from costat.models import ConversationTurn, LlmCallRecord


class SessionStore:
    def __init__(self, session_id: str, base_dir: Path, model: str, dataset_meta: dict) -> None:
        self.session_id = session_id
        self.base_dir = base_dir
        self.model = model
        self.dataset_meta = dataset_meta
        self.started_at = datetime.now(timezone.utc)
        self.turn_count = 0
        self.conversation_history: list[ConversationTurn] = []
        self.llm_calls: list[LlmCallRecord] = []
        self.pipeline_results: dict[str, object] = {}

    @classmethod
    def create(
        cls,
        dataset_meta: dict,
        model: str,
        base_dir: Path | None = None,
    ) -> "SessionStore":
        root = base_dir or (Path.home() / ".costat" / "sessions")
        root.mkdir(parents=True, exist_ok=True)
        return cls(session_id=str(uuid4()), base_dir=root, model=model, dataset_meta=dataset_meta)

    def add_turn(self, role: str, content: str, pipeline_step: str | None = None) -> None:
        self.turn_count += 1
        self.conversation_history.append(
            ConversationTurn(
                turn=self.turn_count,
                role=role,
                content=content,
                pipeline_step=pipeline_step,
            )
        )

    def add_llm_call(
        self,
        pipeline_step: str,
        request: dict,
        response: dict,
        latency_ms: int,
    ) -> None:
        self.llm_calls.append(
            LlmCallRecord(
                call_id=str(uuid4()),
                pipeline_step=pipeline_step,
                timestamp=datetime.now(timezone.utc).isoformat(),
                request=request,
                response=response,
                latency_ms=latency_ms,
                quality=None,
            )
        )

    def update_pipeline_results(self, key: str, value: object) -> None:
        self.pipeline_results[key] = value

    def close(self) -> Path:
        ended_at = datetime.now(timezone.utc)
        payload = {
            "session_meta": {
                "session_id": self.session_id,
                "started_at": self.started_at.isoformat(),
                "ended_at": ended_at.isoformat(),
                "costat_version": "0.1.0",
                "model": self.model,
                "dataset": self.dataset_meta,
            },
            "conversation_history": [asdict(turn) for turn in self.conversation_history],
            "llm_calls": [asdict(call) for call in self.llm_calls],
            "pipeline_results": self.pipeline_results,
        }
        file_name = f"{self.started_at.date()}_{self.session_id}.json"
        file_path = self.base_dir / file_name
        file_path.write_text(json.dumps(payload, indent=2), encoding="utf-8")
        return file_path