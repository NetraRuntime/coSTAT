import subprocess
from pathlib import Path


def export_pdf(markdown_path: Path, pdf_path: Path) -> Path:
    subprocess.run(["pandoc", str(markdown_path), "-o", str(pdf_path)], check=True)
    return pdf_path