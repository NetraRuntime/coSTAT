from rich.console import Console

from costat.ui.renderer import CliRenderer


def test_renderer_prints_status_line() -> None:
    console = Console(record=True)
    renderer = CliRenderer(console=console)

    renderer.status("EDA complete", "pass", "3 continuous · 1 categorical")

    assert "EDA complete" in console.export_text()