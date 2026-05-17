import json
from pathlib import Path


def list_sessions(session_dir: Path | None = None) -> list[Path]:
    root = session_dir or (Path.home() / ".costat" / "sessions")
    if not root.exists():
        return []
    return sorted(root.glob("*.json"))


def export_training_data(session_dir: Path, output_path: Path, quality: int = 1) -> Path:
    lines: list[str] = []
    for session_path in sorted(session_dir.glob("*.json")):
        payload = json.loads(session_path.read_text(encoding="utf-8"))
        for call in payload.get("llm_calls", []):
            if call.get("quality") != quality:
                continue
            record = {
                "messages": call["request"].get("messages", []),
                "completion": call["response"].get("content", ""),
                "metadata": {
                    "pipeline_step": call.get("pipeline_step"),
                    "session_file": session_path.name,
                },
            }
            lines.append(json.dumps(record))
    output_path.write_text("\n".join(lines), encoding="utf-8")
    return output_path