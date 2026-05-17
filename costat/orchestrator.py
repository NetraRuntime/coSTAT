from dataclasses import asdict
from pathlib import Path

from costat.config import load_config
from costat.output.markdown import write_markdown_report
from costat.pipeline.assumptions import check_independent_t_assumptions
from costat.pipeline.eda import summarize_dataframe
from costat.pipeline.explanation import generate_explanation
from costat.pipeline.ingestion import load_dataset, profile_dataset
from costat.pipeline.missing import profile_missingness
from costat.pipeline.parametric import run_independent_t_test
from costat.pipeline.question import run_question_dialogue
from costat.pipeline.selector import select_test
from costat.session import SessionStore


class CoStatOrchestrator:
    def __init__(self, base_dir: Path | None = None, llm_factory=None) -> None:
        self.base_dir = base_dir
        self.llm_factory = llm_factory

    def run(self, dataset_path: Path, ask_user) -> dict[str, object]:
        config = load_config()
        frame = load_dataset(dataset_path)
        dataset_profile = profile_dataset(frame)
        session_store = SessionStore.create(
            dataset_meta={
                "filename": dataset_path.name,
                "rows": len(frame),
                "columns": len(frame.columns),
                "schema": {column: meta["dtype"] for column, meta in dataset_profile.items()},
            },
            model=config.openrouter_model,
            base_dir=self.base_dir,
        )
        llm = self.llm_factory(session_store, config.openrouter_model) if self.llm_factory else None
        eda_summary = summarize_dataframe(frame)
        missing_summary = profile_missingness(frame)
        question = run_question_dialogue(ask_user=ask_user, llm_client=llm, session_store=session_store)
        assumptions = check_independent_t_assumptions(frame, outcome=question.outcome_variable, group=question.grouping_variable)
        selected_test = select_test(question, assumptions, likert_policy={})
        result = run_independent_t_test(
            frame,
            outcome=question.outcome_variable,
            group=question.grouping_variable,
            equal_var=(selected_test == "independent_t_test"),
        )
        explanation = generate_explanation(llm_client=llm, mode=config.explanation_mode, analysis=result)
        question_payload = asdict(question)
        output_root = (self.base_dir or Path.cwd()) / "output"
        output_root.mkdir(parents=True, exist_ok=True)
        report_path = write_markdown_report(
            output_root / f"costat_{session_store.session_id}.md",
            analysis={
                "research_question": question_payload,
                "data_summary": {
                    "rows": len(frame),
                    "columns": len(frame.columns),
                    "schema": {column: meta["dtype"] for column, meta in dataset_profile.items()},
                },
                "assumption_checks": assumptions,
                "main_results": result,
                "interpretation": explanation,
            },
        )
        session_store.update_pipeline_results("research_question_card", question_payload)
        session_store.update_pipeline_results("assumption_checks", assumptions)
        session_store.update_pipeline_results("test_selected", selected_test)
        session_store.update_pipeline_results("test_results", result)
        session_store.update_pipeline_results("eda_summary", eda_summary)
        session_store.update_pipeline_results("missing_summary", missing_summary)
        session_store.update_pipeline_results("interpretation", explanation)
        session_path = session_store.close()
        return {
            "dataset_profile": dataset_profile,
            "eda_summary": eda_summary,
            "missing_summary": missing_summary,
            "question_card": question_payload,
            "assumptions": assumptions,
            "selected_test": selected_test,
            "test_result": result,
            "interpretation": explanation,
            "report_path": report_path,
            "session_path": session_path,
        }