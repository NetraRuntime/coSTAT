import subprocess
from pathlib import Path


def export_latex(markdown_path: Path, tex_path: Path) -> Path:
    subprocess.run(["pandoc", str(markdown_path), "-o", str(tex_path)], check=True)
    return tex_path