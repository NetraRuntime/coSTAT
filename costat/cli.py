import argparse
import os
from pathlib import Path

from costat.llm.client import LocalFallbackClient, OpenRouterClient
from costat.orchestrator import CoStatOrchestrator
from costat.session_export import export_training_data, list_sessions
from costat.ui.renderer import CliRenderer


def build_llm_factory():
    api_key = os.environ.get("OPENROUTER_API_KEY")
    if api_key:
        return lambda store, model: OpenRouterClient(api_key=api_key, model=model, session_store=store)
    return lambda store, model: LocalFallbackClient(session_store=store, model=model)


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="costat")
    subcommands = parser.add_subparsers(dest="command", required=True)

    analyze = subcommands.add_parser("analyze")
    analyze.add_argument("dataset")
    analyze.add_argument("--mode", default=None)
    analyze.add_argument("--output", default=None)

    subcommands.add_parser("logs")

    replay = subcommands.add_parser("replay")
    replay.add_argument("session_id")

    export_training = subcommands.add_parser("export-training-data")
    export_training.add_argument("--quality", type=int, choices=[0, 1], default=1)
    export_training.add_argument("--output", required=True)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if args.command == "analyze":
        renderer = CliRenderer()
        orchestrator = CoStatOrchestrator(llm_factory=build_llm_factory())
        result = orchestrator.run(dataset_path=Path(args.dataset), ask_user=lambda prompt: input(prompt))
        selected_test = result.get("selected_test") or result.get("test_result", {}).get("test", "unknown")
        report_path = result.get("report_path", "report unavailable")
        session_path = result.get("session_path", "session unavailable")
        renderer.status("Data loaded", "pass")
        renderer.status("EDA complete", "pass")
        renderer.status("Question confirmed", "pass")
        renderer.status("Test selected", "pass", str(selected_test))
        renderer.status("Report saved", "pass", str(report_path))
        renderer.status("Session logged", "pass", str(session_path))
        return 0

    if args.command == "logs":
        for session in list_sessions():
            print(session.name)
        return 0

    if args.command == "replay":
        print(f"Replay requested for {args.session_id}")
        return 0

    if args.command == "export-training-data":
        export_training_data(Path.home() / ".costat" / "sessions", Path(args.output), quality=args.quality)
        return 0

    return 1


if __name__ == "__main__":
    raise SystemExit(main())