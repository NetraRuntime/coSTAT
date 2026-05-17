from pathlib import Path

import nbformat


def write_notebook_report(output_path: Path, title: str, markdown_body: str) -> Path:
    notebook = nbformat.v4.new_notebook()
    notebook.cells = [
        nbformat.v4.new_markdown_cell(f"# {title}"),
        nbformat.v4.new_markdown_cell(markdown_body),
    ]
    output_path.write_text(nbformat.writes(notebook), encoding="utf-8")
    return output_path