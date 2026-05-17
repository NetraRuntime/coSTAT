from pathlib import Path

from costat.output.markdown import write_markdown_report


def test_write_markdown_report_creates_expected_sections(tmp_path: Path) -> None:
    output_path = tmp_path / "report.md"
    write_markdown_report(
        output_path,
        analysis={
            "research_question": {"goal": "compare_groups"},
            "data_summary": {"rows": 10},
            "assumption_checks": {"normality": "pass"},
            "main_results": {"test": "welch_t_test"},
            "interpretation": "Example interpretation",
        },
    )

    text = output_path.read_text()

    assert "# CoStat Report" in text
    assert "## Main Results" in text
    assert "Example interpretation" in text