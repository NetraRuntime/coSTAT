from pathlib import Path

from costat.output.notebook import write_notebook_report
from costat.output.pptx import write_pptx_report


def test_write_notebook_report_creates_ipynb(tmp_path: Path) -> None:
    path = write_notebook_report(tmp_path / "report.ipynb", title="CoStat Report", markdown_body="Hello")
    assert path.exists()


def test_write_pptx_report_creates_pptx(tmp_path: Path) -> None:
    path = write_pptx_report(tmp_path / "report.pptx", title="CoStat Report", bullets=["Result 1", "Result 2"])
    assert path.exists()