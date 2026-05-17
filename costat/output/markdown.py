import json
from pathlib import Path


def write_markdown_report(output_path: Path, analysis: dict[str, object]) -> Path:
    lines = [
        "# CoStat Report",
        "",
        "## Research Question",
        json.dumps(analysis.get("research_question", {}), indent=2),
        "",
        "## Data Summary",
        json.dumps(analysis.get("data_summary", {}), indent=2),
        "",
        "## Assumption Checks",
        json.dumps(analysis.get("assumption_checks", {}), indent=2),
        "",
        "## Main Results",
        json.dumps(analysis.get("main_results", {}), indent=2),
        "",
        "## Interpretation",
        str(analysis.get("interpretation", "")),
    ]
    output_path.write_text("\n".join(lines), encoding="utf-8")
    return output_path